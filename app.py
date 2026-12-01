import time
from datetime import datetime, timedelta
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title='Lubricants Plant Digital Twin', page_icon='🏭', layout='wide')
st.markdown('''<style>
.block-container{padding-top:1rem}.hero{background:linear-gradient(100deg,#102f49,#0876a8);color:white;padding:18px 24px;border-radius:14px}.hero h1{margin:0}.hero p{margin:4px 0 0;color:#dceef7}.asset{color:white;border-radius:12px;padding:14px;min-height:150px;box-shadow:0 3px 9px #0002}.asset h3{margin:6px 0}.big{font-size:26px;font-weight:700}.small{font-size:13px;opacity:.9}.pill{background:#ffffff33;padding:3px 9px;border-radius:12px;font-size:12px;font-weight:700}.alert{padding:10px 12px;margin:6px 0;border-left:5px solid #f5a623;background:#fff8e8;border-radius:7px}.critical{border-color:#d64545;background:#fff1f1}[data-testid="stSidebar"]{background:#102f49}[data-testid="stSidebar"] *{color:white}</style>''', unsafe_allow_html=True)

@st.cache_data
def base_data():
    assets=pd.DataFrame([
      ['BT-01','Blending Tank',30000,'Blending',21600,'Hydraulic Oil Grade A','BATCH-00138','JOB-00348','PO-10051 / PO-10072',72,90],
      ['BT-02','Blending Tank',20000,'Available',0,'PRODUCT-UNASSIGNED','BATCH-N/A','JOB-N/A','PO-N/A',0,0],
      ['BT-03','Blending Tank',25000,'Waiting QC',23200,'Heavy Duty Engine Oil Grade C','BATCH-00137','JOB-00347','PO-10049',93,93],
      ['BT-04','Blending Tank',12000,'Material Hold',4200,'Gear Oil Grade D','BATCH-00139','JOB-00349','PO-10078',35,60],
      ['HT-01','Holding Tank',25000,'Ready',22000,'Hydraulic Oil Grade B','BATCH-00135','JOB-00345','PO-10038',88,88],
      ['HT-02','Holding Tank',20000,'QC Hold',15600,'Engine Oil Grade B','BATCH-00136','JOB-00346','PO-10043',78,78],
      ['HT-03','Holding Tank',30000,'Available',0,'PRODUCT-UNASSIGNED','BATCH-N/A','JOB-N/A','PO-N/A',0,0],
      ['FL-01','Filling Line',12000,'Running',8160,'Hydraulic Oil Grade B','BATCH-00135','JOB-00345','FPO-20080',68,100],
      ['FL-02','Filling Line',8000,'Running',4480,'Engine Oil Grade E','BATCH-00134','JOB-00344','FPO-20081',56,100],
      ['FL-03','Filling Line',10000,'Blocked by QC',0,'Heavy Duty Engine Oil Grade C','BATCH-00137','JOB-00347','FPO-20084',0,100]],
      columns=['Asset','Type','Capacity_L','Status','Qty_L','Product','Batch','JobOrder','SAP_Order','Progress','Target'])
    orders=pd.DataFrame([
      ['JOB-00344','PO-10042','Engine Oil Grade E','BATCH-00134',8000,'FL-02','Filling','On Track','Valuated','CUSTOMER-05'],
      ['JOB-00345','PO-10038','Hydraulic Oil Grade B','BATCH-00135',22000,'HT-01 / FL-01','Filling','On Track','Valuated','CUSTOMER-01'],
      ['JOB-00346','PO-10043','Engine Oil Grade B','BATCH-00136',15600,'HT-02','QC Hold','At Risk','Valuated','CUSTOMER-02'],
      ['JOB-00347','PO-10049','Heavy Duty Engine Oil Grade C','BATCH-00137',23200,'BT-03 / FL-03','Waiting QC','Delayed','Non-Valuated','CUSTOMER-03'],
      ['JOB-00348','PO-10051 + PO-10072','Hydraulic Oil Grade A','BATCH-00138',30000,'BT-01','Blending','On Track','Valuated','CUSTOMER-01'],
      ['JOB-00349','PO-10078','Gear Oil Grade D','BATCH-00139',12000,'BT-04','Material Hold','At Risk','Non-Valuated','CUSTOMER-04'],
      ['JOB-00350','PO-10082','Synthetic Engine Oil Grade F','BATCH-00140',20000,'BT-02','Planned','On Track','Valuated','CUSTOMER-06']],
      columns=['JobOrder','SAP_Process_Order','Product','Batch','Planned_L','Resource','Stage','Health','Valuation','Customer'])
    qc=pd.DataFrame([
      ['SAMPLE-018','BATCH-00135','Hydraulic Oil Grade B','Released','Test Parameter A',46.8,'SPEC-RANGE-01'],
      ['SAMPLE-019','BATCH-00136','Engine Oil Grade B','Pending','Test Parameter B',None,'SPEC-RANGE-02'],
      ['SAMPLE-020','BATCH-00137','Heavy Duty Engine Oil Grade C','In Test','Test Parameter B',14.2,'SPEC-RANGE-03'],
      ['SAMPLE-021','BATCH-00138','Hydraulic Oil Grade A','Sample Due','TEST-PENDING',None,'SPEC-PENDING']],
      columns=['Sample','Batch','Product','Status','Test','Result','Specification'])
    comp=pd.DataFrame([
      ['JOB-00348','Base Stock A',16580,16420,-160,'OK'],['JOB-00348','Base Stock B',3808,3815,7,'OK'],['JOB-00348','Additive Package A',1792,1805,13,'OK'],['JOB-00348','Modifier A',224,220,-4,'OK'],['JOB-00349','Additive Package B',252,95,-157,'Shortage']],
      columns=['JobOrder','Component','Expected_kg','Actual_kg','Variance_kg','Status'])
    exceptions=pd.DataFrame([
      ['EX-1042','Critical','FL-03','Filling blocked: BATCH-00137 is not released by QC',38,'Quality'],['EX-1043','High','BT-04','Additive Package B short by 157 kg',22,'Material'],['EX-1044','Medium','HT-02','QC result pending beyond target time',47,'Quality'],['EX-1045','Medium','FL-02','Output rate 9% below plan',31,'Performance'],['EX-1046','Low','BT-01','Consumption varies 0.7% from expected',12,'Consumption']],
      columns=['ID','Severity','Asset','Description','Age_min','Category'])
    schedule=pd.DataFrame([
      ['BT-01','Blend JOB-00348','2026-12-01 08:10','2026-12-01 12:00','Blending'],['BT-02','Blend JOB-00350','2026-12-01 13:00','2026-12-01 18:30','Planned'],['BT-03','QC wait JOB-00347','2026-12-01 08:30','2026-12-01 11:00','Waiting QC'],['BT-04','Blend JOB-00349','2026-12-01 08:45','2026-12-01 17:00','Material Hold'],['HT-01','Hold JOB-00345','2026-12-01 07:00','2026-12-01 14:30','Ready'],['HT-02','QC hold JOB-00346','2026-12-01 07:10','2026-12-01 14:00','QC Hold'],['FL-01','Fill JOB-00345','2026-12-01 08:00','2026-12-01 13:30','Running'],['FL-02','Fill JOB-00344','2026-12-01 08:15','2026-12-01 15:00','Running'],['FL-03','Fill JOB-00347','2026-12-01 11:00','2026-12-01 17:20','Blocked by QC']],
      columns=['Resource','Task','Start','Finish','Status'])
    schedule[['Start','Finish']]=schedule[['Start','Finish']].apply(pd.to_datetime)
    return assets,orders,qc,comp,exceptions,schedule

B,O,Q,C,X,S=base_data()
COL={'Blending':'#0876a8','Available':'#71899b','Waiting QC':'#f5a623','Material Hold':'#d64545','Ready':'#00a651','QC Hold':'#f5a623','Running':'#00a651','Blocked by QC':'#d64545','Planned':'#7f67b5'}
if 'ticks' not in st.session_state: st.session_state.ticks=0
if 'selected_asset' not in st.session_state: st.session_state.selected_asset='BT-03'

st.sidebar.markdown('## 🏭 DEMO PLANT\n### Digital Twin POC')
page=st.sidebar.radio('Navigate',['Plant Overview','Live Plant Flow','Production Timeline','Orders & Batches','Quality Twin','Material Consumption','Exceptions','Data & Architecture'])
st.sidebar.markdown('---')
live=st.sidebar.toggle('Live simulation',True)
interval=st.sidebar.select_slider('Refresh interval (seconds)',[5,10,30,60],value=10)
if st.sidebar.button('Reset simulation'): st.session_state.ticks=0; st.rerun()
st.sidebar.info('All names, identifiers and records are synthetic/sensitized. No production-system write-back.')

# deterministic linked simulation: each refresh advances one simulation minute
n=st.session_state.ticks
E=B.copy()
# Active blend grows toward 90% before QC sampling
p=min(90,72+n*2); E.loc[E.Asset=='BT-01',['Progress','Qty_L']]=[p,round(30000*p/100)]
# Filling consumes HT-01 and advances FL-01
fp=min(100,68+n*3); used=max(0,(fp-68)*120); E.loc[E.Asset=='FL-01',['Progress','Qty_L']]=[fp,round(12000*fp/100)]; E.loc[E.Asset=='HT-01',['Qty_L','Progress']]=[max(0,22000-used),round(max(0,22000-used)/25000*100)]
# FL-02 progresses more slowly
fp2=min(100,56+n*2); E.loc[E.Asset=='FL-02',['Progress','Qty_L']]=[fp2,round(8000*fp2/100)]
# after 6 ticks BT-03 QC releases and FL-03 starts filling
Q2=Q.copy(); X2=X.copy()
if n>=6:
 Q2.loc[Q2.Batch=='BATCH-00137','Status']='Released'
 E.loc[E.Asset=='BT-03','Status']='Ready for Transfer'
 E.loc[E.Asset=='FL-03','Status']='Running'
 f3=min(100,(n-6)*5); E.loc[E.Asset=='FL-03',['Progress','Qty_L']]=[f3,round(10000*f3/100)]
 X2=X2[X2.ID!='EX-1042']
# age remaining events
X2['Age_min']=X2.Age_min+n
simtime=datetime(2026,12,1,9,17)+timedelta(minutes=n)

def select_asset(asset): st.session_state.selected_asset=asset

def card(r):
 color=COL.get(r.Status,'#0876a8')
 return f'<div class="asset" style="background:linear-gradient(140deg,{color},#102f49)"><span class="pill">{r.Status}</span><h3>{r.Asset}</h3><div class="big">{r.Progress:.0f}%</div><div>{r.Qty_L:,.0f} / {r.Capacity_L:,.0f} L</div><div class="small">{r.Product}</div><div class="small">{r.Batch} · {r.JobOrder}</div></div>'

def clickable_asset(r,key):
 st.markdown(card(r),unsafe_allow_html=True)
 if st.button(f'Inspect {r.Asset}',key=key,use_container_width=True): select_asset(r.Asset); st.rerun()

def detail(asset):
 r=E[E.Asset==asset].iloc[0]
 st.markdown(f'### Asset detail: {asset}')
 a,b=st.columns([1,2])
 with a:
  fig=go.Figure(go.Indicator(mode='gauge+number',value=r.Progress,title={'text':r.Asset},gauge={'axis':{'range':[0,100]},'bar':{'color':COL.get(r.Status,'#0876a8')}}));fig.update_layout(height=250,margin=dict(l=20,r=20,t=50,b=10));st.plotly_chart(fig,use_container_width=True)
 with b:
  st.dataframe(pd.DataFrame({'Field':['Type','Status','Product','Batch','JobOrder','SAP order','Quantity','Capacity'],'Value':[r.Type,r.Status,r.Product,r.Batch,r.JobOrder,r.SAP_Order,f'{r.Qty_L:,.0f} L',f'{r.Capacity_L:,.0f} L']}),hide_index=True,use_container_width=True)
  q=Q2[Q2.Batch==r.Batch]
  if len(q): st.info(f"QC: {q.iloc[0].Status} · {q.iloc[0].Sample} · {q.iloc[0].Test}")

st.markdown(f'<div class="hero"><h1>Lubricants Plant Digital Twin</h1><p>{page} · Simulated plant time {simtime:%d %b %Y %H:%M} · Step {n}</p></div>',unsafe_allow_html=True);st.write('')
if page=='Plant Overview':
 cs=st.columns(5)
 vals=[('Active Jobs','5'),('WIP Volume',f'{E[~E.Type.eq("Filling Line")].Qty_L.sum():,.0f} L'),('Lines Running',f'{(E.Type.eq("Filling Line") & E.Status.eq("Running")).sum()} / 3'),('QC Released',str((Q2.Status=='Released').sum())),('Open Exceptions',str(len(X2)))]
 for c,(k,v) in zip(cs,vals):c.metric(k,v)
 for typ,title in [('Blending Tank','Blending Tanks'),('Holding Tank','Holding Tanks'),('Filling Line','Filling Lines')]:
  st.subheader(title); rows=E[E.Type==typ]; cols=st.columns(len(rows))
  for col,(_,r) in zip(cols,rows.iterrows()):
   with col: clickable_asset(r,f'ov_{r.Asset}')
 st.divider();detail(st.session_state.selected_asset)
elif page=='Live Plant Flow':
 cols=st.columns(3)
 for col,typ,title in [(cols[0],'Blending Tank','BLENDING →'),(cols[1],'Holding Tank','HOLDING / QC →'),(cols[2],'Filling Line','FILLING')]:
  with col:
   st.subheader(title)
   for _,r in E[E.Type==typ].iterrows():clickable_asset(r,f'flow_{r.Asset}')
 detail(st.session_state.selected_asset)
elif page=='Production Timeline':
 fig=px.timeline(S,x_start='Start',x_end='Finish',y='Resource',color='Status',text='Task',color_discrete_map=COL);fig.update_yaxes(autorange='reversed');fig.update_layout(height=540);st.plotly_chart(fig,use_container_width=True);st.dataframe(S,hide_index=True,use_container_width=True)
elif page=='Orders & Batches':
 st.dataframe(O,hide_index=True,use_container_width=True);batch=st.selectbox('Batch drill-down',O.Batch);r=O[O.Batch==batch].iloc[0];st.info(f'{r.Customer} → {r.SAP_Process_Order} → {r.JobOrder} → {r.Batch} → {r.Resource}')
elif page=='Quality Twin':
 st.dataframe(Q2,hide_index=True,use_container_width=True);batch=st.selectbox('Quality record',Q2.Batch);r=Q2[Q2.Batch==batch].iloc[0]
 if r.Status=='Released':st.success(f'{batch} released for downstream use.')
 else:st.error(f'{batch} not released. Transfer/filling remains blocked in this simulated workflow.')
elif page=='Material Consumption':
 job=st.selectbox('JobOrder',C.JobOrder.unique());df=C[C.JobOrder==job];fig=go.Figure();fig.add_bar(name='Expected',x=df.Component,y=df.Expected_kg);fig.add_bar(name='Actual',x=df.Component,y=df.Actual_kg);fig.update_layout(barmode='group',height=360,yaxis_title='kg');st.plotly_chart(fig,use_container_width=True);st.dataframe(df,hide_index=True,use_container_width=True)
elif page=='Exceptions':
 st.dataframe(X2,hide_index=True,use_container_width=True);fig=px.bar(X2.groupby('Category',as_index=False).size(),x='Category',y='size',color='Category',text='size');fig.update_layout(height=330,showlegend=False);st.plotly_chart(fig,use_container_width=True)
else:
 st.code('ERP / manufacturing records → cloud data views → Streamlit Digital Twin\nScheduler / Digital Job Order ───────────────┘\nQC Sample / inspection results ──────────────┘\nPLC / SCADA (future, read-only first) ───────┘')
 st.markdown('''### Sensitized production data model
- `DIM_ASSET`: generic equipment identifiers and capacities
- `FACT_ASSET_STATE`: timestamped status, quantity, anonymous batch and mode
- `FACT_JOB_ORDER`: synthetic job-to-process-order relationship
- `FACT_BATCH_TRACE`: anonymous product, batch, customer and source/destination
- `FACT_QUALITY_STATE`: synthetic sample, test and release decision
- `FACT_CONSUMPTION`: generic base stocks/additive packages and consumption
- `FACT_EXCEPTION`: simulated severity, asset, acknowledgement and closure

**Data-sensitization rule:** no real product/material names, customer names, process/filling order numbers, JobOrder IDs, batch IDs, samples, specifications or formulation/component names are used in this POC. Quantities and timestamps are also demonstration values.''')
 maps={'assets.csv':E,'orders.csv':O,'quality.csv':Q2,'components.csv':C,'exceptions.csv':X2,'schedule.csv':S};name=st.selectbox('Sample dataset',maps);st.download_button('Download sanitized CSV',maps[name].to_csv(index=False).encode(),name,'text/csv')

st.markdown('---');st.caption('Fully synthetic/sensitized demonstration data · No connection to a production system')
# Auto-refresh last, so controls and clicks render first. One refresh = one simulated minute.
if live:
 time.sleep(interval)
 st.session_state.ticks += 1
 st.rerun()

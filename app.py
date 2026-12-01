import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(page_title='Gulf Plant Digital Twin', page_icon='🏭', layout='wide')
st.markdown('''<style>
.block-container{padding-top:1rem}.hero{background:linear-gradient(100deg,#082c4c,#0077ad);color:white;padding:18px 24px;border-radius:14px}.hero h1{margin:0}.hero p{margin:4px 0 0;color:#d9eef8}.asset{color:white;border-radius:12px;padding:14px;min-height:145px;box-shadow:0 3px 9px #0002}.asset h3{margin:5px 0}.big{font-size:27px;font-weight:700}.small{font-size:13px;opacity:.9}.pill{background:#ffffff33;padding:3px 9px;border-radius:12px;font-size:12px;font-weight:700}.alert{padding:10px 12px;margin:6px 0;border-left:5px solid #f5a623;background:#fff8e8;border-radius:7px}.critical{border-color:#d64545;background:#fff1f1}[data-testid="stSidebar"]{background:#082c4c}[data-testid="stSidebar"] *{color:white}</style>''',unsafe_allow_html=True)

NOW=datetime(2026,11,30,17,30)
@st.cache_data
def data():
 e=pd.DataFrame([
 ['BT-01','Blending Tank',30000,'Blending',21600,'Gulf Harmony AW 68','B2601138','JO-260348','10023451 / 10023472',72],['BT-02','Blending Tank',20000,'Available',0,'—','—','—','—',0],['BT-03','Blending Tank',25000,'Waiting QC',23200,'Gulf Superfleet Supreme 15W-40','B2601137','JO-260347','10023449',93],['BT-04','Blending Tank',12000,'Material Hold',4200,'Gulf Gear MP 80W-90','B2601139','JO-260349','10023478',35],['HT-01','Holding Tank',25000,'Ready',22000,'Gulf Harmony AW 46','B2601135','JO-260345','10023438',88],['HT-02','Holding Tank',20000,'QC Hold',15600,'Gulf Formula G 5W-30','B2601136','JO-260346','10023443',78],['HT-03','Holding Tank',30000,'Available',0,'—','—','—','—',0],['FL-01','Filling Line',12000,'Running',8160,'Gulf Harmony AW 46','B2601135','JO-260345','20014580',68],['FL-02','Filling Line',8000,'Running',4480,'Gulf Pride 4004 20W-50','B2601134','JO-260344','20014581',56],['FL-03','Filling Line',10000,'Delayed',2800,'Gulf Superfleet Supreme 15W-40','B2601137','JO-260347','20014584',28]],columns=['Asset','Type','Capacity_L','Status','Qty_L','Product','Batch','JobOrder','SAP_Order','Progress'])
 o=pd.DataFrame([
 ['JO-260344','10023442','Gulf Pride 4004 20W-50','B2601134',8000,'FL-02','Filling','On Track','Valuated','Gulf Oil Marine'],['JO-260345','10023438','Gulf Harmony AW 46','B2601135',22000,'HT-01 / FL-01','Filling','On Track','Valuated','Gulf Singapore'],['JO-260346','10023443','Gulf Formula G 5W-30','B2601136',15600,'HT-02','QC Hold','At Risk','Valuated','White Label Customer A'],['JO-260347','10023449','Gulf Superfleet Supreme 15W-40','B2601137',23200,'BT-03 / FL-03','Waiting QC','Delayed','Non-Valuated','Toll Customer B'],['JO-260348','10023451 + 10023472','Gulf Harmony AW 68','B2601138',30000,'BT-01','Blending','On Track','Valuated','Gulf Singapore'],['JO-260349','10023478','Gulf Gear MP 80W-90','B2601139',12000,'BT-04','Material Hold','At Risk','Non-Valuated','Toll Customer C'],['JO-260350','10023482','Gulf Ultrasynth X 5W-40','B2601140',20000,'BT-02','Planned','On Track','Valuated','Gulf Malaysia']],columns=['JobOrder','SAP_Process_Order','Product','Batch','Planned_L','Resource','Stage','Health','Valuation','Customer'])
 q=pd.DataFrame([['QS-018','B2601135','Gulf Harmony AW 46','Released','Viscosity @40C',46.8,'41.4–50.6'],['QS-019','B2601136','Gulf Formula G 5W-30','Pending','Viscosity @100C',None,'9.3–12.5'],['QS-020','B2601137','Gulf Superfleet Supreme 15W-40','In Test','Viscosity @100C',14.2,'12.5–16.3'],['QS-021','B2601138','Gulf Harmony AW 68','Sample Due',None,None,'—']],columns=['Sample','Batch','Product','Status','Test','Result','Specification'])
 c=pd.DataFrame([['JO-260348','Base Oil 150N',16580,16420,-160,'OK'],['JO-260348','Base Oil 500N',3808,3815,7,'OK'],['JO-260348','Hydraulic Additive PKG',1792,1805,13,'OK'],['JO-260348','Viscosity Improver',224,220,-4,'OK'],['JO-260349','EP Additive Package',252,95,-157,'Shortage']],columns=['JobOrder','Component','Expected_kg','Actual_kg','Variance_kg','Status'])
 x=pd.DataFrame([['EX-1042','Critical','FL-03','Filling blocked: B2601137 not released by QC',38,'Quality'],['EX-1043','High','BT-04','EP Additive Package short by 157 kg',22,'Material'],['EX-1044','Medium','HT-02','QC result pending beyond target time',47,'Quality'],['EX-1045','Medium','FL-02','Output rate 9% below plan',31,'Performance'],['EX-1046','Low','BT-01','Consumption varies 0.7% from expected',12,'Consumption']],columns=['ID','Severity','Asset','Description','Age_min','Category'])
 s=pd.DataFrame([['BT-01','Blend JO-260348','2026-11-30 14:10','2026-11-30 19:00','Blending'],['BT-02','Blend JO-260350','2026-11-30 20:00','2026-12-01 01:30','Planned'],['BT-03','QC wait JO-260347','2026-11-30 16:00','2026-11-30 18:00','Waiting QC'],['BT-04','Blend JO-260349','2026-11-30 16:45','2026-12-01 01:00','Material Hold'],['HT-01','Hold JO-260345','2026-11-30 09:00','2026-11-30 22:30','Ready'],['HT-02','QC hold JO-260346','2026-11-30 11:10','2026-12-01 02:00','QC Hold'],['FL-01','Fill JO-260345','2026-11-30 13:30','2026-11-30 20:30','Running'],['FL-02','Fill JO-260344','2026-11-30 15:00','2026-11-30 23:00','Running'],['FL-03','Fill JO-260347','2026-11-30 18:00','2026-12-01 00:20','Delayed']],columns=['Resource','Task','Start','Finish','Status']);s[['Start','Finish']]=s[['Start','Finish']].apply(pd.to_datetime)
 return e,o,q,c,x,s
E,O,Q,C,X,S=data(); colors={'Blending':'#0067a8','Available':'#71899b','Waiting QC':'#f5a623','Material Hold':'#d64545','Ready':'#00a651','QC Hold':'#f5a623','Running':'#00a651','Delayed':'#d64545','Planned':'#7f67b5'}

def card(r):
 return f'<div class="asset" style="background:linear-gradient(140deg,{colors.get(r.Status,"#607d8b")},#082c4c)"><span class="pill">{r.Status}</span><h3>{r.Asset}</h3><div class="big">{r.Progress}%</div><div>{r.Qty_L:,.0f} / {r.Capacity_L:,.0f} L</div><div class="small">{r.Product}</div><div class="small">{r.Batch} · {r.JobOrder}</div></div>'

st.sidebar.markdown('## 🏭 GULF\n### Plant Digital Twin')
page=st.sidebar.radio('Navigate',['Plant Overview','Live Plant Flow','Production Timeline','Orders & Batches','Quality Twin','Material Consumption','Exceptions','Data & Architecture'])
st.sidebar.markdown('---'); st.sidebar.toggle('Live simulation',True); st.sidebar.select_slider('Refresh interval',[5,10,30,60],value=30,format_func=lambda n:f'{n} sec');st.sidebar.info('Synthetic POC. No SAP, Snowflake, PLC or SCADA write-back.')
st.markdown(f'<div class="hero"><h1>Gulf Plant Digital Twin</h1><p>{page} · Simulated plant time {NOW:%d %b %Y %H:%M} SGT</p></div>',unsafe_allow_html=True);st.write('')

if page=='Plant Overview':
 cols=st.columns(5)
 for col,(a,b,d) in zip(cols,[('Active Job Orders','5','+1 planned'),('WIP Volume','99,480 L',''),('Lines Running','2 / 3','1 delayed'),('QC Released','1 / 4',''),('Open Exceptions','5','2 priority')]):col.metric(a,b,d)
 for typ,title in [('Blending Tank','Blending'),('Holding Tank','Holding'),('Filling Line','Filling')]:
  st.subheader(title); rows=E[E.Type==typ]; cs=st.columns(len(rows))
  for col,(_,r) in zip(cs,rows.iterrows()):col.markdown(card(r),unsafe_allow_html=True)
 st.subheader('Operational attention')
 for _,r in X.head(3).iterrows():st.markdown(f'<div class="alert {"critical" if r.Severity in ["Critical","High"] else ""}"><b>{r.Severity} · {r.Asset}</b><br>{r.Description} ({r.Age_min} min)</div>',unsafe_allow_html=True)
elif page=='Live Plant Flow':
 a,b,c=st.columns(3)
 for col,typ,title in [(a,'Blending Tank','BLENDING →'),(b,'Holding Tank','HOLDING / QC →'),(c,'Filling Line','FILLING')]:
  with col:
   st.subheader(title)
   for _,r in E[E.Type==typ].iterrows():st.markdown(card(r),unsafe_allow_html=True);st.write('')
 asset=st.selectbox('Inspect asset',E.Asset);r=E[E.Asset==asset].iloc[0];u,v=st.columns([1,2])
 with u:
  fig=go.Figure(go.Indicator(mode='gauge+number',value=r.Progress,title={'text':r.Asset},gauge={'axis':{'range':[0,100]},'bar':{'color':colors.get(r.Status)}}));fig.update_layout(height=260);st.plotly_chart(fig,use_container_width=True)
 with v:st.dataframe(pd.DataFrame({'Field':['Type','Status','Product','Batch','JobOrder','SAP order','Quantity'],'Value':[r.Type,r.Status,r.Product,r.Batch,r.JobOrder,r.SAP_Order,f'{r.Qty_L:,.0f} L']}),hide_index=True,use_container_width=True)
elif page=='Production Timeline':
 pick=st.multiselect('Status',S.Status.unique(),default=list(S.Status.unique()));df=S[S.Status.isin(pick)];fig=px.timeline(df,x_start='Start',x_end='Finish',y='Resource',color='Status',text='Task',color_discrete_map=colors);fig.update_yaxes(autorange='reversed');fig.update_layout(height=540);st.plotly_chart(fig,use_container_width=True);st.dataframe(df,hide_index=True,use_container_width=True)
elif page=='Orders & Batches':
 a,b,c=st.columns(3);val=a.multiselect('Valuation',O.Valuation.unique(),default=list(O.Valuation.unique()));stage=b.multiselect('Stage',O.Stage.unique(),default=list(O.Stage.unique()));cust=c.multiselect('Customer',O.Customer.unique(),default=list(O.Customer.unique()));df=O[O.Valuation.isin(val)&O.Stage.isin(stage)&O.Customer.isin(cust)];st.dataframe(df,hide_index=True,use_container_width=True);batch=st.selectbox('Batch drill-down',df.Batch if len(df) else ['No result'])
 if len(df):
  r=df[df.Batch==batch].iloc[0];st.info(f'Customer {r.Customer} → SAP process order {r.SAP_Process_Order} → JobOrder {r.JobOrder} → Batch {r.Batch} → Resource {r.Resource}')
elif page=='Quality Twin':
 cs=st.columns(4)
 for col,status in zip(cs,['Released','In Test','Pending','Sample Due']):col.metric(status,(Q.Status==status).sum())
 st.dataframe(Q,hide_index=True,use_container_width=True);batch=st.selectbox('Quality record',Q.Batch);r=Q[Q.Batch==batch].iloc[0]
 if r.Status=='Released':st.success(f'{batch} is released for downstream use.')
 else:st.error(f'{batch} is not released. Transfer or filling should remain blocked in the operating workflow.')
 st.caption('SAP inspection lot/usage decision or the approved QMS remains authoritative.')
elif page=='Material Consumption':
 job=st.selectbox('JobOrder',C.JobOrder.unique());df=C[C.JobOrder==job];fig=go.Figure();fig.add_bar(name='Expected',x=df.Component,y=df.Expected_kg);fig.add_bar(name='Actual',x=df.Component,y=df.Actual_kg);fig.update_layout(barmode='group',height=370,yaxis_title='kg');st.plotly_chart(fig,use_container_width=True);st.dataframe(df,hide_index=True,use_container_width=True)
 if (df.Status=='Shortage').any():r=df[df.Status=='Shortage'].iloc[0];st.error(f'{r.Component} is {abs(r.Variance_kg):,.0f} kg below expected requirement.')
elif page=='Exceptions':
 sev=st.multiselect('Severity',['Critical','High','Medium','Low'],default=['Critical','High','Medium','Low']);df=X[X.Severity.isin(sev)];st.dataframe(df,hide_index=True,use_container_width=True);fig=px.bar(X.groupby('Category',as_index=False).size(),x='Category',y='size',color='Category',text='size');fig.update_layout(height=330,showlegend=False);st.plotly_chart(fig,use_container_width=True);st.markdown('**Response sequence:** QA prioritize B2601137 → Production/Warehouse resolve BT-04 additive shortage → QC complete B2601136 → Filling investigate FL-02 rate loss.')
else:
 st.code('SAP S/4HANA 2023 → Snowflake views → Streamlit Digital Twin\nScheduler / JobOrder ────────────────┘\nQC Sample / inspection results ─────┘\nPLC / SCADA (future, read-only) ─────┘')
 st.markdown('''### Production data entities
- `DIM_ASSET`: tanks, filling lines, capacities, permitted products and cleaning attributes
- `FACT_ASSET_STATE`: timestamped status, level, quantity, active batch and mode
- `FACT_JOB_ORDER`: JobOrder-to-SAP process-order mapping, including combined compatible blends
- `FACT_BATCH_TRACE`: material, batch, customer, valuation type and source/destination
- `FACT_QUALITY_STATE`: sample, inspection lot, result and usage decision
- `FACT_CONSUMPTION`: BOM, reservation, goods issue and physical consumption
- `FACT_EXCEPTION`: severity, owner, acknowledgement and closure

### Controls
Use read-only integration first. Keep SAP authoritative for process orders, material movements, batches and accounting. Keep distinct filling process orders traceable even where compatible demand is consolidated into one physical blending JobOrder.''')
 maps={'equipment.csv':E,'orders.csv':O,'quality.csv':Q,'components.csv':C,'exceptions.csv':X,'schedule.csv':S};name=st.selectbox('Sample dataset',maps);st.download_button('Download CSV',maps[name].to_csv(index=False).encode(),name,'text/csv')
st.markdown('---');st.caption('Synthetic Gulf Plant Digital Twin demonstration · No production-system connection')

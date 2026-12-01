# Sensitized Lubricants Plant Digital Twin POC

All business data in this package is synthetic/sensitized. This version also makes every plant asset clickable and implements a functioning live simulation.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Simulation
- Toggle **Live simulation** on/off from the sidebar.
- Select a 5, 10, 30 or 60 second refresh interval.
- Each refresh advances the simulation by one simulated minute.
- BT-01 blend progress changes, FL-01/FL-02 filling advances, HT-01 inventory decreases, exception ages increase.
- After six simulation steps, BATCH-00137 receives a simulated QC release and FL-03 begins filling.
- Use **Reset simulation** to return to the initial state.

## Clickable objects
Every blending tank, holding tank and filling line has an **Inspect** button. Selection persists and opens the asset detail including its batch, anonymous job/order identifiers and QC state.

## Sensitization
The app uses generic product names (for example, `Hydraulic Oil Grade A`), anonymous customers (`CUSTOMER-01`), synthetic orders (`PO-10051`), JobOrders (`JOB-00348`), batches (`BATCH-00138`), sample IDs and generic component/test/specification labels. Quantities and timestamps are demonstration values as well.

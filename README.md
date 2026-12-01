# Gulf Plant Digital Twin Streamlit POC

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Open `http://localhost:8501` if it does not open automatically.

The POC contains synthetic records only. It demonstrates blending/holding/filling assets, production timeline, JobOrder and SAP process-order traceability, QC release controls, component consumption, exceptions, valuated/non-valuated examples, and a proposed Snowflake data model.

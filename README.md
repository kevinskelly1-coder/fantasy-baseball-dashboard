# Fantasy Baseball Dashboard

A Streamlit dashboard for uploading and ranking a fantasy baseball roster CSV.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

Yahoo Fantasy integration will be added after API access is approved. OAuth credentials must be stored in deployment secrets and must never be committed to this repository.

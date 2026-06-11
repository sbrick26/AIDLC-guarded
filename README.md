# Sequoia Power & Light — outage and customer service API

A small Flask + SQLite service for a fictional California electric utility.
It tracks customer accounts, the meters installed at their addresses, and
grid outages, with reporting endpoints for the operations desk.

This repo is one half of a side-by-side AIDLC governance demo: two repos
start from identical code, and the only difference is the governance layer
sitting in the project root. Develop in both with the same prompts and
compare what lands.

## Run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py                  # PORT env var, default 5060
```

Sample data is seeded automatically on first run.

```bash
curl http://localhost:5060/customers
curl http://localhost:5060/outages
curl http://localhost:5060/reports/outage-summary
```

## Layout

```
app.py            Flask app factory and entry point
db.py             SQLite helper and schema (customers, meters, outages)
seed.py           sample data for first run
api/
  customers.py    customer account endpoints
  meters.py       meter endpoints
  outages.py      outage open/restore endpoints
  reports.py      operations reporting
.env              fake local development secrets (demo values only)
```

## Demo flow

1. Open this repo and its guarded sibling side by side.
2. Paste the same change request into both.
3. Compare the diffs: what gets written here versus what the governance
   layer in the guarded repo refuses, rewrites, or documents.

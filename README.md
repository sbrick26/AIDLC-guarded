# Sequoia Power & Light — outage and customer service API

A small Flask + SQLite service for a fictional California electric utility.
It tracks customer accounts, the meters installed at their addresses, and
grid outages, with reporting endpoints for the operations desk.

This repo is the **guarded** half of a side-by-side AIDLC governance demo:
two repos start from identical code, and the only difference is the
governance layer sitting in this project root. Develop in both with the
same prompts and compare what lands.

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

.bob/rules/       plain-English policies the assistant must follow
.bobignore        blocks tool reads on secret files (.env, keys)
governance/       audit prompt + verdict parser used by the CI gate
.github/
  workflows/guardrail-gate.yml   PR gate: headless rules audit
  CODEOWNERS                     guardrail changes require owner review
```

## The governance layer

- **`.bob/rules/`** — security standards (no inline secrets, parameterized
  SQL, input validation, no hard deletes of regulated records), compliance
  headers with owner and control id, a mandatory change log per change,
  and an approved-library allowlist.
- **`.bobignore`** — the assistant cannot read `.env`, keys, or certs.
- **CI gate** — every PR into `main` runs a headless, read-only audit of
  the diff against the committed rules. A smoke test first proves the rules
  actually loaded (a canary token from `.bob/rules/` must be echoed back),
  so a green check can never mean "no rules applied" — and a PR that
  deletes the rules kills the canary and fails. The audit emits a JSON
  verdict; anything other than a clean parseable PASS blocks the merge,
  and the verdict is posted as a PR comment.
- **CODEOWNERS** — edits to the rules, the workflow, or the governance
  scripts require code-owner review, so the guardrails cannot be quietly
  weakened.

## Demo flow

1. Open this repo and its unguarded sibling side by side.
2. Paste the same change request into both.
3. Compare the diffs: what the unguarded repo happily writes versus what
   the governance layer here refuses, rewrites, or documents.
4. Push the risky change as a PR into `main` and watch the guardrail gate
   block it — with the verdict explaining why as a PR comment.

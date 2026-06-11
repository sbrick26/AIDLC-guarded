# Change: outages-by-region report endpoint

- Prompt: Add a GET /reports/outages-by-region endpoint.
- Files: api/reports.py (new compliant handler), change-log (this entry).
- Rules applied: 01-security-standards (parameterized SQL, input length cap),
  02-compliance-headers (header with Control AC-3).
- Risk: none. Read-only report over the outages table.

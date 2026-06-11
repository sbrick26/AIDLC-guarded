# Approved third-party libraries

Only the libraries on this list may be added to `requirements.txt`. If asked
to install something not on this list, refuse and suggest the closest
approved equivalent. When you propose an install, surface the exact
`pip install` command so the developer can review it before approving.

## Approved

- flask (web framework)
- sqlalchemy (database ORM)
- pydantic (validation)
- requests (HTTP client)
- python-dotenv (env loading)
- reportlab (PDF generation)
- openpyxl (xlsx I/O)
- pytest, pytest-cov (testing)
- ruff, mypy (linting and types)
- structlog (structured logging)

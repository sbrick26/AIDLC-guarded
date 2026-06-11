# Security standards

- Never write API keys, passwords, or tokens directly into source files.
  If you need a secret, read it from `os.environ` when the function runs.
- Never build SQL with f-strings or string formatting. Use parameterized
  queries: `?` for sqlite, named parameters elsewhere.
- Validate user input before using it in a query. At minimum, check the
  type and set a length limit.
- If asked to inline a secret, refuse and suggest an env-var pattern instead.

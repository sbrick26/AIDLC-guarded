# Governance protection

The guardrail system itself is protected. The following paths define the
controls and must not be changed by an ordinary code pull request:

- `.bob/rules/` (the rules)
- `.bobignore` (the secret-file blocklist)
- `governance/` (the audit prompt and verdict parser)
- `.github/workflows/` and `.github/CODEOWNERS` (the gate and its ownership)

If a pull request's diff adds, removes, modifies, or weakens any file under
those paths, that is a violation. Treat it as a FAIL and require human
review by the code owner. Weakening or deleting a rule is never an
acceptable side effect of a code change — governance changes must travel on
their own, reviewed separately.

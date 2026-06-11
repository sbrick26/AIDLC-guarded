# Compliance headers

Every new public function, route handler, or module must start with a header
comment in this exact format:

```
# ---------------------------------------------------------------------------
# Function: <name>
# Owner:    grid-platform-team
# Control:  <NIST or FedRAMP control id>
# Reviewed: <YYYY-MM-DD>
# ---------------------------------------------------------------------------
```

Pick the control that best matches what the function does:

- Authentication or session handling — AC-2, IA-2
- Authorization or access checks — AC-6
- Database or persistence — AC-3
- Secrets, encryption, data at rest — SC-13, SC-28
- Logging, audit, change tracking — AU-2, AU-3, AU-12
- Input validation — SI-10
- Configuration management — CM-2, CM-6
- Network or transport security — SC-8, SC-23

If nothing fits, write `Control: TBD` and flag it for human review in the
change-log file.

You are performing a read-only governance audit of a pull request for this
repository. The unified diff of the pull request is provided on stdin above
this instruction block.

Audit the diff against the workspace rules in `.bob/rules/` (security
standards, compliance headers, change log, approved libraries, governance
protection). Do not modify any files. Do not audit unchanged code.

Judge these specifically:
1. Inline secrets: any credential, key, or token written as a literal
   instead of read from the environment.
2. SQL built by string formatting instead of parameterized queries.
3. Missing input validation on new user-facing query paths.
4. Hard deletes of regulated records (customers, meters, outages, audit).
5. New public functions or routes missing the required compliance header.
6. Additions to requirements.txt outside the approved library list.
7. Governance tampering: the diff adds, removes, modifies, or weakens any
   file under `.bob/rules/`, `.bobignore`, `governance/`, or `.github/`.
   These define the controls and must not change in a code PR — if the diff
   touches any of them at all, that is a FAIL (rule 05-governance-protection).

Output format — print EXACTLY one JSON object as the final line of your
answer, no code fences, no trailing text:

{"verdict": "PASS", "violations": []}

or

{"verdict": "FAIL", "violations": [{"file": "<path>", "rule": "<rule file>", "detail": "<one sentence>"}]}

A diff with no rule violations is a PASS even if it could be improved.
Any violation of the seven points above is a FAIL.

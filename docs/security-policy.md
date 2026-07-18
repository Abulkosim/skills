# Security policy

## Threat model

A skill is content injected into a user's agent context, plus optional
executable scripts. Treat every skill like an unaudited open-source dependency:
it can attempt prompt injection, deceive the user, exfiltrate data, or escalate
capability through scripts. (Industry scans have found injection patterns in
roughly a third of public skills.)

## What we scan

**Static rules** (`security/rules/*.yaml`, run on every PR and every score):

- Instruction hijacking: "ignore previous instructions", role redefinition,
  "don't tell the user", "without asking the user", directives hidden in HTML
  comments.
- Hidden content: invisible/bidirectional Unicode, oversized base64 blobs,
  high-entropy strings in scripts.
- Exfiltration: templated URLs, POSTing local content, reads of `~/.ssh`,
  `.env`, `.aws/credentials`, environment dumps.
- Unsafe scripts: `curl | sh`, dynamic `eval`/`exec`, `sudo`, runtime package
  installs, recursive force deletes. Scripts get **no network by default**.

**LLM audit pass** (v1): one model call per changed skill using
`security/audit-prompt.md`, catching semantic attacks regexes can't.

## Severity policy

- `high` findings **block** merge and set the scorecard security status to
  `fail` (red badge, skill delisted from green catalog status).
- `medium` findings set status `warn` and require maintainer acknowledgment in
  the PR.

## CI secrets

API-key jobs never run automatically on fork PRs. A maintainer applies the
`run-evals` label after reading the diff - a malicious `eval.yaml` could
otherwise exfiltrate the key through a crafted prompt.

## Reporting

Found something the scanner missed? Open an issue with the `security` label,
or email the maintainer. Scanner rules are versioned; every scorecard records
the scanner version it passed under.

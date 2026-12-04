# Security Policy

## Reporting a Vulnerability

If you discover a security issue, unsafe command pattern, secret leak, or path-traversal risk in these skills or scripts, please report it using **GitHub Private Vulnerability Reporting** (`Security` tab -> `Advisories` -> `Report a vulnerability` on this repository).

Please do not open a public issue for undisclosed security vulnerabilities or secret leaks.

## Scope & Guarantees

- These skills are text instructions and lightweight validation/asset scripts (`tools/validate.py`, `tools/make_assets.py`).
- They contain no telemetry, no automatic uploaders, no credential readers, and no external API keys.
- Any external tool or MCP server remains optional and subject to the user's explicit approval gates before installation or large downloads.

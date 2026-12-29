# Contributing

Open an issue for significant changes. Keep each skill focused, portable and concise. A skill directory contains `SKILL.md` and, if needed, Markdown files directly inside `references/`, named with lowercase letters, digits and hyphens. The security check refuses anything else there. Use original content or material with compatible redistribution rights and preserve required attribution. Do not include private project instructions, credentials, personal information, or internal infrastructure details. Do not add automatic tool approvals or commands that publish, deploy or mutate remote services without explicit authorization.

Before submitting a pull request, run `python3 scripts/validate.py`, `python3 scripts/security_check.py` and `python3 -m unittest discover -s tests -v`. Describe what changed and what was actually tested. Include limitations and any dependencies. Contributions are licensed under the repository's MIT license.

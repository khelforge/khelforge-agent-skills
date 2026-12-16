# KhelForge Agent Skills

A small collection of reusable, reviewable software engineering workflows for AI coding assistants supporting the [Agent Skills format](https://agentskills.io/specification).

Early-stage release candidate. No production integration, adoption or client compatibility is claimed.

| Skill | Use case |
| --- | --- |
| regression-testing | Verify bug fixes and contract preservation |
| evidence-review | Review changes and actual verification evidence |
| safe-release | Prepare releases with explicit authorization and safeguards |
| failure-state-audit | Distinguish empty data from request failures |

## Use

Review a skill's `SKILL.md` first. Copy its entire directory to a skill location supported by your coding assistant, or explicitly provide the file to the assistant as task guidance. Follow the client documentation for discovery and installation. Skills are instructions, not a permission grant; the user's and repository's authorization rules still apply. No installer, external service, or credential is required.

## Verify locally

Requires Python 3.9 or later. No third-party Python packages are needed.

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

The local validator checks the restricted, flat metadata format used in this collection. It is not a full YAML parser or official conformance suite. Client activation and behavior must be evaluated separately.

## Contributing

Propose a focused workflow, include reproducible examples where useful, and run the local checks. See [CONTRIBUTING.md](CONTRIBUTING.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).

## License

MIT (see [LICENSE](LICENSE)). This license applies only to the contents of this repository, not other KhelForge projects.

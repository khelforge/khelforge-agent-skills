# KhelForge Agent Skills

Reusable engineering and creative workflows for AI coding assistants supporting the [Agent Skills format](https://agentskills.io/specification).

Each workflow is an independent Markdown file. Choose the one that fits the task. The collection is an early release candidate. See the [v0.1.0 release candidate changelog](CHANGELOG.md).

## Skill catalog

| Skill | Use case |
| --- | --- |
| [ai-engineering](skills/ai-engineering/SKILL.md) | Evaluate models, inference runtimes, retrieval and privacy-preserving fallbacks. |
| [backend-engineering](skills/backend-engineering/SKILL.md) | Implement APIs, transactions, background jobs and compatible migrations. |
| [brand-design](skills/brand-design/SKILL.md) | Create original marks, visual identity systems and tested asset variants. |
| [desktop-development](skills/desktop-development/SKILL.md) | Handle windows, IPC, file access, packaging and recovery in desktop applications. |
| [devops-infrastructure](skills/devops-infrastructure/SKILL.md) | Review infrastructure drift, deployment plans and operational recovery. |
| [evidence-review](skills/evidence-review/SKILL.md) | Review changes and actual verification evidence. |
| [failure-state-audit](skills/failure-state-audit/SKILL.md) | Distinguish empty data from request failures. |
| [film-production](skills/film-production/SKILL.md) | Learn, produce and review original films. See the [animatic correction instructions](agent.md) and [practical VFX lessons](docs/film-production-tools.md). |
| [frontend-design](skills/frontend-design/SKILL.md) | Design responsive pages, forms, navigation and dialogs with accessible interactions. |
| [game-development](skills/game-development/SKILL.md) | Build playable mechanics, controls, levels and reliable restart behavior. |
| [graphics-engineering](skills/graphics-engineering/SKILL.md) | Debug render passes, GPU synchronization, resource lifetime and image quality. |
| [kernel-development](skills/kernel-development/SKILL.md) | Work on boot paths, memory, interrupts and drivers with isolated machine tests. |
| [mcp-development](skills/mcp-development/SKILL.md) | Implement and test Model Context Protocol tools, resources and transports. |
| [performance-engineering](skills/performance-engineering/SKILL.md) | Profile latency, throughput, memory and resource use under matched conditions. |
| [regression-testing](skills/regression-testing/SKILL.md) | Verify bug fixes and contract preservation. |
| [research-engineering](skills/research-engineering/SKILL.md) | Design empirical studies, reproducible experiments and literature comparisons. |
| [safe-release](skills/safe-release/SKILL.md) | Prepare releases with explicit authorization and safeguards. |
| [security-engineering](skills/security-engineering/SKILL.md) | Enforce access boundaries and verify protective controls using synthetic fixtures. |
| [system-architecture](skills/system-architecture/SKILL.md) | Compare component boundaries, ownership, reliability and migration options. |
| [technical-writing](skills/technical-writing/SKILL.md) | Produce verified tutorials, API references, migration guides and runbooks. |

## Use

Review a skill's `SKILL.md` first. Copy its entire directory to a skill location supported by your coding assistant, or explicitly provide the file to the assistant as task guidance. Follow the client documentation for discovery and installation. Skills are instructions, not a permission grant; the user's and repository's authorization rules still apply. The instructions require no installer, service or credential. Producing media uses the tools available in the project.

See [installation instructions](docs/installation.md), [practical examples](docs/examples.md) and the [release checklist](docs/release-checklist.md).

For film review, the [four-shot exercise](docs/film-production-tools.md#direct-a-fault-across-four-shots) connects acting, sound and editing. The optional [Blender grip check](docs/film-production-tools.md#inspect-a-moving-grip-in-blender) includes a synthetic scene for testing contact between frames. Both are separate from the portable instructions.

## Film workshops

| Workshop | Practical outcome |
| --- | --- |
| [Production review](docs/production-review.md) | Reconcile shot timing, split edits, credits and bilingual take records with the [plan checker](scripts/check_production_plan.py) |
| [Asset tools](docs/asset-tools.md) | Test UniRig, MapAnything, Hunyuan3D and Poly Haven on suitable shots and [check finished exports](scripts/check_export.py) |
| [Model building](docs/modeling.md) | Scale, topology, UVs, materials and an editable [Blender selector](scripts/build_selector.py) |
| [Characters](docs/characters.md) | Face and body rigs, hands, eyes, skin, hair, garments and worn devices |
| [Casting across time](docs/cast-continuity.md) | Rehearse age changes, match a time jump and [compare breakdowns](scripts/check_cast.py) |
| [Product lighting](docs/selector-lighting.md) | Build an [animated Index study](scripts/selector_showcase.py), stage four camera moves and time the mechanical sounds |
| [Sets and vehicles](docs/worlds.md) | Rooms, markets, crowds, landscapes, moving machinery, transport and weather |
| [Animation](docs/animation.md) | Blocking, motion curves, retargeting, contact, acting, camera work and secondary motion |
| [Sound review](docs/sound-review.md) | Compare language mixes, ambience, protected silence and transient timing on local PCM files |

## Verify locally

Use a maintained Python version (CI targets 3.11 and 3.14) and Git. No third-party Python packages are needed.

```sh
python3 scripts/validate.py
python3 scripts/security_check.py
python3 -m unittest discover -s tests -v
```

The local validator checks the restricted, flat metadata format used in this collection. It is not a full YAML parser or official conformance suite. The security check is a narrow tracked-file policy, not comprehensive secret scanning or a security audit. It checks the current working tree's tracked files, not history. Client activation and behavior must be evaluated separately.

## Contributing

Propose a focused workflow, include reproducible examples where useful, and run the local checks. See [CONTRIBUTING.md](CONTRIBUTING.md). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).

## License

MIT (see [LICENSE](LICENSE)). This license applies only to the contents of this repository. Separate productions retain their own rights. Using the workflow grants no rights to a private screenplay, dialogue, characters, voice, music or film.

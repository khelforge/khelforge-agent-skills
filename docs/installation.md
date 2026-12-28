# Installation

The skills are plain Markdown instructions following the [Agent Skills specification](https://agentskills.io/specification). Review the source and choose a trusted revision before copying. No executable skill attachments or credentials are required.

## Project installation

Download or clone this repository into a separate directory. In your target project, copy each selected skill directory (not the enclosing `skills` directory) into the location for your client. For example, copy `skills/regression-testing` so the final file is `.agents/skills/regression-testing/SKILL.md`. Do not overwrite an existing skill without reviewing the differences.

| Client | Project directory | Official documentation |
| --- | --- | --- |
| Codex | `.agents/skills/` | [OpenAI manual installation](https://developers.openai.com/api/reference/cli) |
| Claude Code | `.claude/skills/` | [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Google Antigravity | `.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills/) |

Codex and Antigravity may share the same project directory. Install only once there. Claude Code uses a separate directory. Prefer project-local installation to avoid affecting unrelated projects.

For film-production, the installed file includes the animatic correction procedure, a short exercise and a tool map. For a detailed correction pass, explicitly give the assistant [agent.md](../agent.md) from the same revision as a reference. Copying only the skill directory leaves this optional file in the repository. Keep any existing project instructions intact. For the extended workshop, provide the [tool guide](film-production-tools.md). Keep the production master, media and rights records in your private workspace.

For a full film review, keep the entire reviewed checkout available beside the installed instructions. Compare the checkout and installed SKILL.md byte for byte. Tell the assistant the checkout path for the current session. Review [production review](production-review.md) before using the optional [plan checker](../scripts/check_production_plan.py). A project with just the installed Markdown can use the manual procedure. Never copy private production records into the reusable checkout.

### Optional workshops

Keep a separate reviewed checkout of this repository for the [model](modeling.md), [character](characters.md), [environment](worlds.md), [animation](animation.md) and [audio](sound-review.md) exercises. The [selector builder](../scripts/build_selector.py) runs in a fresh Blender session. The [audio checker](../scripts/check_sound.py) uses standard Python and a private map outside the checkout. Neither tool runs during installation. The Blender exercises are separate from Python CI.

### Optional Blender contact check

Use the [grip exercise](film-production-tools.md#inspect-a-moving-grip-in-blender) from a separate reviewed checkout. The [probe](../scripts/blender_contact.py) and [synthetic control](../tests/blender_contact_scene.py) use Blender's bundled Python and stay outside the installed skill. The exercise is opt-in. It requires no add-on or change to Blender preferences. Keep local scene paths and measurements private. If Blender is unavailable, use the manual contact and camera review in [agent.md](../agent.md) and mark the geometry measurement unverified.

## Discovery and smoke test

Open a new session in an authorized disposable project. Check that the selected skill appears in the client's skill interface, explicitly request the skill, and use the read-only example in [examples](examples.md). Record the client version, skill revision, discovery, activation, result and any unexpected tool actions. For Claude Code and Antigravity, use the corresponding slash command when available. Do not treat successful discovery as proof of correct agent behavior.

## Removal

Remove only the copied skill directory after checking it contains no user changes. Restart or reload the client as documented. No system configuration or global permissions need changing.

## Compatibility status

Directory mappings are documentation-based; actual client installation, discovery and behavior have not yet been verified. This is not a vendor endorsement or certification.

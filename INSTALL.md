# Install RiR

RiR is a skill directory consumed by a coding agent. Install the entire `rir/` folder, not only its Markdown entry point. The agent performs the migration; the included Python helper compares CLI processes.

## Claude Code

From the project you want to migrate, clone the source into a new, unused folder:

```sh
git clone https://github.com/bvts/rir.git rir-skill
```

macOS / Linux:

```sh
mkdir -p .claude/skills
cp -R rir-skill/rir .claude/skills/rir
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force .claude/skills
Copy-Item -Recurse rir-skill/rir .claude/skills/rir
```

Use an unoccupied destination; do not merge over an existing installation. Confirm `.claude/skills/rir/SKILL.md` exists, then start a new Claude Code session and invoke `/rir`. See [Claude Code's skill documentation](https://code.claude.com/docs/en/skills).

## Codex

Clone as above. Copy the skill into `.agents/skills/rir` instead:

macOS / Linux:

```sh
mkdir -p .agents/skills
cp -R rir-skill/rir .agents/skills/rir
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force .agents/skills
Copy-Item -Recurse rir-skill/rir .agents/skills/rir
```

Confirm `.agents/skills/rir/SKILL.md` exists, start a new agent session, and invoke `$rir`. The included `agents/openai.yaml` provides Codex display metadata. See [Codex skills](https://developers.openai.com/codex/skills).

## Other agents

Use an agent that supports `SKILL.md` directories, following its own installation path and invocation syntax. Alternatively, ask it to read `rir/SKILL.md` and the referenced files directly. Host permissions and context limits still apply. No application migration has been certified across all agent hosts by this repository.

## Prerequisites

- Access to the original project, its dependencies, tests, and launch environment.
- A coding agent with file editing and command execution enabled for the migration.
- Rust and the appropriate platform tools when building the replacement. Choose and pin them per migration.
- Python 3.10+ if using the CLI comparison helper. No Python packages are needed for that helper.
- Browser and image comparison tools when visual fidelity is relevant.

## First migration

Ask the agent to analyze and rewrite the project using `rir`, preserve the original, and write its evidence under `.rir/` in the migration workspace. The default replacement destination is `rir-output/` if it is unoccupied. Review the report and its unverified states before replacing the original.

## Verify the installation source

Run the helper's regression suite from the cloned repository:

```sh
python -m unittest discover -s rir/scripts -p "test_*.py" -v
```

These tests verify the comparison helper, not the quality of an arbitrary application rewrite. Host discovery and end-to-end migration must be checked in your own agent environment.

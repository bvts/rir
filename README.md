<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="branding/logo/rir-wordmark-dark.svg">
    <img src="branding/logo/rir-wordmark-light.svg" width="230" alt="RiR">
  </picture>
</p>

<h1 align="center">New foundations. Same intent.</h1>

<p align="center">A developer skill for careful Rust rewrites.<br>Understand the original. Change the implementation. Verify what matters.</p>

<p align="center">
  <a href="https://github.com/bvts/rir/actions/workflows/checks.yml"><img src="https://github.com/bvts/rir/actions/workflows/checks.yml/badge.svg" alt="Project checks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-14233E" alt="MIT license"></a>
  <a href="https://bvts.github.io/rir/"><img src="https://img.shields.io/badge/website-RiR-2464E8" alt="RiR website"></a>
</p>

<p align="center"><a href="#get-started">Get started</a> · <a href="rir/SKILL.md">Read the skill</a> · <a href="INSTALL.md">Installation</a> · <a href="CONTRIBUTING.md">Contribute</a></p>

---

RiR (Rewrite in Rust) gives a coding agent a structured process for migrating existing software while preserving observable behavior, interfaces, data, and visual fidelity. It pairs migration instructions with compatibility guides and a small, dependency-free CLI comparison helper.

**Current scope:** an agent skill and verification tooling. Rewrites are performed by your coding agent with the source project and its toolchain available. Performance gains and compatibility must be established for each migration; this repository does not include a standalone migration engine or published rewrite benchmarks.

## The workflow

| Phase | Work | Evidence |
| --- | --- | --- |
| **01 / Analyze** | Trace features, dependencies, interfaces, assets, and persistence. Capture the original. | Baseline fixtures and a feature inventory. |
| **02 / Plan** | Choose Rust boundaries and frameworks around actual constraints. | Component mapping, acceptance checks, and rollback plan. |
| **03 / Rewrite** | Migrate working slices with idiomatic Rust. Retain required runtimes where justified. | Runnable changes and resumable progress records. |
| **04 / Verify** | Compare behavior, inspect visuals, measure performance, and repair regressions. | Coverage matrix, reproduction commands, and a scoped report. |

The original stays available. A passing test is evidence for its tested scope, never proof of universal equivalence.

## Get started

Clone this repository, then copy **the entire `rir/` directory** into your coding agent's project-local skills directory. Run these commands from the project you intend to migrate.

```sh
git clone https://github.com/bvts/rir.git rir-skill
```

For **Claude Code**, the final layout is `.claude/skills/rir/SKILL.md`. For **Codex**, use `.agents/skills/rir/SKILL.md`. Keep the sibling `references/`, `assets/`, `scripts/`, and `agents/` directories with the skill. See [installation instructions](INSTALL.md) for PowerShell and macOS/Linux commands.

Ask your agent:

```text
Use the rir skill to analyze this project, plan and implement a Rust
rewrite in a separate directory, and verify behavior, visuals, and
performance against the original. Preserve interfaces and data.
Report measured results and any unverified behavior explicitly.
```

In Claude Code, you can invoke `/rir`. In Codex, invoke `$rir`. The agent needs its normal source access, execution permissions, and the original and replacement toolchains. Python 3.10+ is required only for the CLI helper; the helper has no third-party dependencies.

## Compare CLI behavior

Adapt [`rir/assets/cli-cases.json`](rir/assets/cli-cases.json) with **real baseline and candidate commands** and independent fixtures. Its checked-in commands are placeholders. Run from this repository:

```sh
python rir/scripts/compare_runs.py path/to/cases.json --output path/to/new-evidence
```

The helper compares exact stdout bytes, stderr bytes, and exit codes. It preserves captured streams, hashes, launch metadata, and a JSON report. Matching nonzero exits can pass. Timeouts and launch failures are blocked checks.

| Exit code | Meaning |
| --- | --- |
| `0` | All configured cases passed. |
| `1` | At least one mismatch, with no blocked cases. |
| `2` | A blocked case or configuration/execution error. |

Use a **new output directory** for each run. Relative working directories resolve from the configuration file's parent. Commands are argv arrays, executed without a shell. Timing is diagnostic, not a controlled benchmark.

This helper is **not a sandbox**. It runs trusted commands and records their output; avoid secrets in fixtures or command arguments. It does not verify filesystem changes, UI, services, or persistence. Its 8 MiB per-stream capture read limit does not bound process output on disk. See the [execution guide](rir/references/execution.md) for its full scope and limits.

## Inside the repository

| Path | Purpose |
| --- | --- |
| [`rir/SKILL.md`](rir/SKILL.md) | The four-phase migration workflow. |
| [`rir/references/`](rir/references/) | Architecture, compatibility, execution, and verification guides. |
| [`rir/scripts/`](rir/scripts/) | CLI comparison helper and its regression tests. |
| [`rir/assets/`](rir/assets/) | Editable CLI fixture configuration. |
| [`branding/logo/`](branding/logo/) | Original Rewrite Gear identity, SVGs, PNGs, and usage notes. |
| [`docs/`](docs/) | Static GitHub Pages website. |

## Development

```sh
python -m unittest discover -s rir/scripts -p "test_*.py" -v
python tools/check_site.py
python -m http.server 3000 --directory docs
```

Open `http://localhost:3000` for the site. No bundler, package install, API key, or external font service is needed. CI runs helper tests on Linux and Windows with Python 3.10 and 3.13, then checks site assets and links. See [contribution guidance](CONTRIBUTING.md), [security reporting](SECURITY.md), and the [project inspection](PROJECT.md).

## License and identity

[MIT](LICENSE). RiR is an independent project. The original Rewrite Gear logo is not the official Rust logo. RiR has no official affiliation with the Rust project, Anthropic, or OpenAI; compatibility documentation does not imply endorsement.

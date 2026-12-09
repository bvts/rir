# Project inspection

## Source and context

The inspected local project consists of `rir/SKILL.md`, four reference guides, Codex interface metadata, a CLI fixture template, and two Python source files. The supplied `bvts/rir` repository was empty when inspected. There was no existing application GUI, logo, Cargo package, standalone rewrite engine, or project benchmark dataset.

All first-party skill instructions, references, JSON/YAML metadata, helper source, and regression tests were read. Python cache files and denied temporary-test directories were excluded from source analysis. The separate promotion workspace was inspected for its plan and visual direction, not edited or published.

## Architecture and implemented behavior

- The skill guides an agent through analysis, planning, implementation, and verification, with phase gates and resumable `.rir/` records.
- Architecture guidance covers CLI, service, browser, desktop, library/native, and mobile/game boundaries. These are decision guides, not certified target support.
- Compatibility guidance covers language semantics, APIs, persistence, asynchronous work, files, and UI behavior.
- The Python helper executes configured baseline/candidate argv arrays without a shell, accepts UTF-8 input, compares exact output bytes and exit codes, and writes streams, hashes, metadata, and a JSON report.
- The helper records mismatches, blocked execution, and configuration errors separately; existing evidence directories are rejected. Its elapsed times are diagnostic only. It neither sandboxes commands nor verifies complete application equivalence.
- Ten regression tests cover matched nonzero exits, stream and status differences, input, newline preservation, timeouts, missing executables, invalid configuration, CLI exit status, and evidence overwrite protection.

## Presentation added

The README and static site explain this implemented scope. The website is plain HTML/CSS/JavaScript with no production dependency install. Installation is documented as copying the complete skill folder into a host's project skill directory. Host discovery and real migration outcomes remain environment-specific and unverified by helper tests.

The identity follows the supplied promotion direction: off-white `#F9FAFD`, pale blue `#E8EDFB`, blue `#2464E8`, navy `#14233E`. The user selected the revised **A / Rewrite Gear** concept: a custom open six-tooth cog, angular R, and a blue replacement segment. Production assets are hand-authored vector geometry rather than a traced official Rust mark. The wordmark reads exactly **RiR**.

The repository includes CI for helper regressions and static file/link validation, plus an Actions workflow for GitHub Pages. Live deployment and CI status should be inspected in GitHub; local success alone does not establish a successful hosted deployment.

## Evidence limits

There is no measured application rewrite, speed or memory claim, universal fidelity claim, official Rust affiliation, or Anthropic/OpenAI endorsement. The promotion outputs remain owned by the other work session. Final rendering may differ slightly from the exploratory generated concept sheet because the delivered SVG uses reproducible geometric paths.

# Execution gates and evidence

## Gate 1: baseline ready

Identify source/destination, source revision or file hashes, toolchain versions, launch commands, feature inventory, and representative fixtures. Preserve the original before editing. Do not begin a broad replacement without enough reference evidence to detect regressions. If baseline execution is blocked, limit claims accordingly and prioritize resolving the blocker or independently verifiable components.

## Gate 2: architecture justified

For every component record current responsibility, target technology, retained code, external contracts, fidelity risks, test IDs, and expected performance benefit with its evidence or hypothesis. Prototype the riskiest boundary before committing to a framework. Avoid a blanket framework substitution when the existing renderer is necessary for fidelity.

## Gate 3: working migration slices

For each slice: select feature IDs; add independent reference fixtures; implement an end-to-end path; build; compare; repair; record results. Keep the application runnable between slices. Do not migrate every layer before discovering that the selected UI cannot reproduce a required screen.

## Gate 4: accepted replacement

Require mapped feature coverage, relevant platform checks, matching behavior, visual verification for UI, compatible persistence, measured performance, and reproducible setup. An unchanged component still needs integration coverage. A passing helper script or test suite alone does not establish full coverage.

Use these concise records rather than generating large speculative documents:

| Record | Required contents |
| --- | --- |
| `.rir/analysis.md` | Source identity, purpose, launch/build, architecture, inventory, exclusions, unknowns, original failures |
| `.rir/plan.md` | Component mapping, chosen architecture, tradeoffs, order, risks, budgets, rollback |
| `.rir/coverage.md` | ID, feature/contract, source location, target location, fixture/check, platform/state, status, evidence |
| `.rir/progress.md` | Current phase, completed IDs, next work, decisions, blockers, exact resume commands |
| `.rir/report.md` | Scope, checks, compatibility deviations, visual results, benchmarks, setup result, limitations |

Generate project setup documentation in the rewritten project's normal documentation location; keep internal migration logs out of end-user interfaces. Never commit secrets or bulky evidence without considering the project's existing conventions. Keep machine-specific absolute paths out of portable launch scripts.

## CLI comparison helper

The helper needs Python 3.10+ and no third-party libraries. Copy `assets/cli-cases.json` into the migration project, replace placeholder commands/fixtures, and use a fresh output directory. Commands are argv arrays executed without a shell. Relative working directories resolve from the config file's parent. Optional `env` values are merged into the inherited environment; specify only sanitized fixture settings. Do not put tokens in argv or fixtures because command metadata and raw outputs are recorded.

Run:

```text
python <skill-dir>/scripts/compare_runs.py .rir/cli-cases.json --output .rir/evidence/cli-run-001
```

Each case can override `baseline` and `candidate` process specs. `stdin` is UTF-8 text and defaults to empty. `timeout_seconds` defaults to 30. Streams compare as exact bytes without implicit trimming, newline conversion, JSON sorting, or normalization. Matching nonzero exits are valid reference behavior. Timeout, launch failure, or capture overflow blocks the case. Exit status is 0 for all passed, 1 for mismatches, and 2 for blocked/configuration errors. Existing evidence directories are rejected.

Use isolated, independent working directories and copied state so running the original cannot change candidate fixtures or vice versa. The helper is not a sandbox and does not control network access, descendants, filesystem side effects, memory consumption, or total output written to temporary files. Its 8 MiB per-stream read limit bounds captured data in memory, not process output on disk. Run only bounded trusted CLI workloads. Use a dedicated process supervisor for services and descendant-process cleanup.

Evidence includes stream bytes, hashes, launch metadata, and a JSON report updated after every finished case. Timing is diagnostic and is not a controlled benchmark. Add independent filesystem/API/UI checks where needed. A suite with zero cases is invalid. Missing evidence or an interrupted run never counts as a pass.

## Recovery

When interrupted, confirm source identity and current changes before resuming from progress records. Invalidate affected baselines if the source changes. Reuse valid evidence only for unchanged source, candidate, fixtures, and environment. After repeated failure of the same approach, inspect the assumption or architecture rather than retrying blindly. Record the smallest reproduction and next concrete action for unavailable prerequisites.

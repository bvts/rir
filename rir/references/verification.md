# Verification protocol

## Baseline and coverage

Capture expectations from the unmodified original. Record revision, commands, fixtures, and existing failures. Freeze seeds, clock, locale, external responses, and relevant environment settings. Use synthetic or sanitized data.

Maintain a matrix: feature/contract, original evidence, replacement check, platform/state, status, evidence path. Separate real integration checks from mocked tests.

## Functional checks

Compare stdout/stderr, exit codes, API statuses/headers/types, missing/null values, ordering where meaningful, authentication, pagination, streaming, side effects, persisted state, and reload behavior. Cover malformed and empty inputs, Unicode, extreme numbers, cancellation, concurrency, recovery, and resource limits relevant to the original. Use fuzz/property testing where justified by parser or boundary risk.

Run formatting, compilation, relevant lints, unit, integration, and end-to-end checks. For Cargo projects run formatting checks, tests, and Clippy when available. Record unavailable tools and skipped platforms explicitly. Avoid redundant tests that mirror implementation.

## Visual checks

Capture matching scenarios with identical viewport, pixel ratio, renderer/OS, fonts, theme, data, clock, and animation times. Include narrow, medium, and wide layouts where supported; navigation, scrolling, focus, accessible names, forms, dialogs, hover, loading, errors, and disabled states.

Produce screenshot overlays or difference images and inspect visually. Choose metrics and tolerances before evaluating the replacement. Use strict comparison in deterministic areas. Document narrowly justified masks for unavoidable nondeterminism. Never hide a defect with a mask. A low aggregate pixel difference does not establish correct content or interactions. Compare animation timing and intermediate frames.

Without browser/screenshot tools, complete other work and mark visual acceptance blocked. A successful build is not visual evidence. Never claim pixel identity across untested rendering environments.

## Performance checks

Use optimized release builds, equivalent functionality, fixtures, hardware, OS, and concurrency. Separate build time, cold start, warm steady state, and end-to-end latency. Include helper processes, retained runtimes, and language-boundary costs.

Repeat representative workloads. Record sample count, median, and tail latency only when supported by sufficient samples. Report throughput, CPU, startup, output size, and peak resident memory where relevant; use consistent process/process-tree memory definitions. Explain measurement noise and unavailable instrumentation. Never infer numerical gains from language choice.

## Repair and completion

For every discrepancy preserve a minimal reproduction, expected/actual evidence, root cause, fix, and regression result. Prove the check fails against the faulty version and passes after repair. Rerun affected integrations; broaden checks when evidence suggests wider impact. Do not retry unavailable external prerequisites blindly.

Complete when the agreed inventory is implemented, required checks pass, setup is reproducible, and limitations are explicit. Say "all captured API cases matched" with case counts and scope rather than claiming universal equivalence. Record coverage gaps even when all executed tests pass.

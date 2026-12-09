# Architecture selection

Choose from project constraints and measured bottlenecks. Record deployment target, distribution, required APIs, and fidelity risks before selecting dependencies.

| Project | Starting approach | Preserve |
| --- | --- | --- |
| CLI/batch | Rust executable, standard library where sufficient | Arguments, streams, exit codes, encodings, signals, files |
| HTTP service | Rust service with compatible protocol boundary | Routes, headers, statuses, authentication, payloads, streaming |
| Browser app | Web renderer with Rust service or measured WASM compute | DOM/CSS, assets, URLs, accessibility, browser APIs |
| Desktop web app | Evaluate Rust host and compatible web renderer | Window behavior, IPC, permissions, updates, renderer differences |
| Native desktop | Evaluate Rust bindings or native UI toolkit | Widgets, fonts, accessibility, platform integrations |
| Library/extension | Rust library with existing ABI or bindings | Ownership, calling conventions, threading, errors, packaging |
| Mobile/game/plugin | Assess supported Rust integration before replacing host | Lifecycle, rendering, input, assets, SDK, distribution |

Prototype the highest fidelity risk early. Avoid choosing WASM just to increase the Rust percentage: include transfer, serialization, startup, and memory overhead. Explain all retained runtimes and code. Do not claim hybrid applications are entirely Rust.

Plan rollback before schema changes. Test legacy formats, malformed data, interrupted writes, and concurrent access. Benchmark real equivalent work rather than a mock that removes original responsibilities.

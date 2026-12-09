# Cross-language compatibility traps

Inspect source semantics before choosing Rust types and serializers. Test only relevant traps, using original outputs as the reference.

| Boundary | Checks |
| --- | --- |
| Numbers | Overflow, arbitrary-precision integers, JS safe integer range, signed zero, NaN/infinity, rounding, division/modulo, decimal money |
| Strings | Bytes versus Unicode scalar values versus graphemes, normalization, slicing, case mapping, locale, invalid encodings |
| Optional data | Absent fields versus null versus empty values; default values and truthiness |
| Collections | Insertion order, stable sorting, tie breaking, duplicate keys, set iteration, mutation during iteration |
| Serialization | Field names/order where observable, date formats, escaping, whitespace, trailing newlines, binary endianness |
| Errors | Status/exit codes, stderr versus stdout, recoverability, messages relied on by clients, cancellation versus failure |
| Time | Timezone, daylight saving transitions, epoch units, monotonic versus wall clocks, timeout and retry semantics |
| Files | Windows/POSIX paths, case sensitivity, permissions, symlinks, atomic writes, newline conventions, lock behavior |
| Network | URL encoding, duplicate query/header fields, cookies, CORS, redirects, cache headers, websocket lifecycle, proxy trust |
| Async | Ordering, backpressure, bounded queues, cancellation propagation, blocking work on async executors, graceful shutdown |
| Persistence | Schema versions, constraints, transactions, isolation, precision, legacy data and interrupted migrations |
| UI | Font metrics, text wrapping, SVG/canvas, stacking, clipping, scroll anchoring, touch/keyboard input, focus restoration |
| Native bindings | ABI/layout, ownership, destructor timing, threading restrictions, panic/unwind boundaries |

Do not use `unwrap()` or `expect()` on routine external failure paths merely to simplify a port. Convert expected failures into compatible errors. Do not hold synchronous locks across asynchronous waits or add unbounded tasks/queues. Measure allocation behavior before trading clarity for manual buffering.

For UI ports preserve exact asset files and licensing notices, font weights/fallbacks, CSS breakpoints, component states, animation curves/durations, and layout constraints. Reusing a screen screenshot as a fake interactive UI is not fidelity. Replacing a real integration with a stub is not implementation.

Classify differences explicitly: rewrite regression, original defect, permitted intentional change, environment variance, or unknown. Fix regressions. Keep original defects distinct so a compatibility migration does not quietly become a redesign.

# Launch verification

Verified on 10 December 2026 (Europe/Warsaw).

The launch results below describe the initial presentation at commit `225aec0`. The later Impeccable refinement is recorded separately at the end of this file.

| Check | Result and scope |
| --- | --- |
| Helper regression tests | All 10 passed locally on Windows / Python 3.15. |
| Hosted CI | All four matrix jobs passed: Ubuntu and Windows, Python 3.10 and 3.13. |
| Static validation | Both HTML pages, 17 SVGs, local asset references, fragments, copy sources, and root documentation links passed. |
| Logo rendering | All source SVGs rasterized successfully. Symbol and wordmark PNGs have alpha channels; wordmark SVG titles read exactly RiR. |
| Logo inspection | Light, dark, and monochrome proof sheet inspected; symbol checked at 16, 24, 32, 48, and 64 px. |
| Responsive website | Connected Chrome checked at 320, 390, 768, 1024, and 1440 px; no horizontal overflow or broken images observed. |
| Interaction | Navigation to installation, both copy buttons, and FAQ disclosure checked in Chrome. No browser errors observed during those checks. |
| GitHub Pages | Deploy Pages workflow succeeded; the live HTTPS site loaded with intact assets and its migration prompt copy action worked. |
| Repository presentation | README renders on GitHub; description, seven topics, and the website link are saved. |
| Publication integrity | Git blob hashes checked against the local source and logo files. A truncated monochrome PNG transfer was detected and corrected before handoff. |

Local reproduction:

```sh
python -m unittest discover -s rir/scripts -p "test_*.py" -v
python tools/check_site.py
python -m http.server 3017 --directory docs
```

The optional scripted `tools/check_browser.cjs` requires Playwright and a matching Chromium installation. Its launch was blocked by the local sandbox, so the responsive and interaction checks above were performed through the connected Chrome browser instead. Its additional clipboard-denial, keyboard, and reduced-motion assertions were not executed; corresponding code was inspected only.

Helper tests and site checks do not certify a real project migration, performance gains, host discovery in Claude Code/Codex, or complete accessibility conformance. The promotion workspace was excluded from publication. Local `.git` writes were denied by the workspace permissions; commits were published directly to GitHub through the connected account.

## Impeccable refinement

The official Impeccable 4.13.1 Codex payload (69 files plus its license) was manually downloaded at revision `ea6c368455ab63a77ae59aabe933fa560691c019`. The npm installer had no offline-cache entry; project `.agents/` writes are restricted, so the payload lives in the ignored `.design-tools/impeccable/` directory. This is a manual download used directly for this task, not a registered slash command or installed hook. Its engine-v0.1.35 download was also blocked. No automated Impeccable detector pass is claimed.

The distill, typeset, craft-floor, and polish guidance informed the typography, hierarchy, simpler sections, SVG controls, and installation region. An independent typography review identified the original readability issues; a separate final source review returned **ship at source-review scope**, with no material source issues. It did not independently certify rendered visuals or assistive technology.

| Refinement check | Result and scope |
| --- | --- |
| Static asset and link validation | Passed after the final edits: both HTML pages, 17 SVGs, fragments, copy sources, poster/video/caption references, and root documentation links. |
| JavaScript syntax | `node --check docs/site.js` passed. |
| Typeface | Self-hosted Mona Sans loaded in the browser; its 137,252-byte WOFF2 matches official Git blob `34cff306d285e8d85a2fb2a822fd95fe0c0efd9c`; OFL license included. |
| Responsive layout | In-app browser checked at 320, 390, 520, 768, 800, 1024, and 1440 px; no horizontal overflow. Hero, workflow, and installation renders inspected. |
| Interactive behavior | Both clipboard actions succeeded, FAQ disclosure opened, and hero anchors reached the intended sections. Final mobile clone-copy check passed after the cleanup. |
| Film | Original source, captions, transcript, attribution, and download preserved. Native playback reached readyState 4, duration 30 seconds; autoplay remains false. |
| Text contrast | Main pair 15.02:1, muted pair 5.68:1, blue on paper 4.95:1, white on installation field 5.93:1, secondary installation text 5.11:1, code-panel text 7.36:1. |
| Browser errors | No errors observed during the interaction checks. |

The connected Chrome debugging session was unavailable; the native browser access request timed out. Visual and interaction verification therefore used the in-app browser. Standalone Playwright remained blocked by local process-launch permissions. The clipboard-denied fallback and reduced-motion behavior were inspected in source, not forced in the browser. No full accessibility-conformance claim is made. The promotion assets and the selected logo were not edited.

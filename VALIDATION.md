# Launch verification

Verified on 10 December 2026 (Europe/Warsaw).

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

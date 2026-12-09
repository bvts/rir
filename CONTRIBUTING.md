# Contributing to RiR

Keep the skill precise, portable, and supported by reproducible evidence. Changes to workflow instructions should explain the concrete failure they prevent and how an agent can determine completion.

1. Open an issue describing the problem or a pull request with a focused change.
2. Keep compatibility and data preservation explicit. Separate rewrite regressions from intentional changes to the original.
3. For helper behavior changes, add a small regression fixture showing the failure and the fix. Avoid network-dependent tests and private project data.
4. Run `python -m unittest discover -s rir/scripts -p "test_*.py" -v` and `python tools/check_site.py`.
5. For site changes, preview `docs/` at narrow and wide widths, check keyboard access and reduced motion, and verify links and copy buttons.

The CLI helper requires Python 3.10+ and the standard library only. Keep the website static and dependency-free. Do not introduce benchmarks, compatibility guarantees, customer claims, or endorsements without evidence. Do not commit credentials, private source projects, large evidence dumps, generated caches, or local video render intermediates.

Brand assets live in `branding/logo/`; the site uses matching copies under `docs/assets/`. `tools/render_brand.cjs` recreates previews with the optional `sharp` package. Logo geometry is authored in `tools/build_brand.py`. The production website does not need these rendering tools.

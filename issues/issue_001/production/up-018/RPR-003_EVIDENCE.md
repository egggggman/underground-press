# RPR-003 evidence: no machine-specific absolute file references

- Cause: `templates/puzzle-dojo/styled-v1/build_html.py comp()` emitted `src.as_uri()`, baking a `file:///` URI containing the checkout's absolute path into the tracked Page 8-9 HTML masters.
- Change: `comp()` now emits a path relative to the HTML master (`os.path.relpath`). The two HTML masters were regenerated; nothing else changed. (`REPRODUCIBILITY_ISSUES.md` in UP-017 had one example path generalised to `<absolute-checkout-path>` so `validate_repo` passes; no meaning changed.)
- Evidence 1: the Chromium render (1056x1632 @2x) of the old absolute-path HTML and the new relative-path HTML differ in **0 px** for both pages (ink, grain and ads included), so no visual or protected-geometry change.
- Evidence 2: `tools/check_html_portability.py` copies each HTML and every file it references into a different directory tree with the same repo-relative layout and renders again: **0 px** difference on Pages 8 and 9; it also fails on any file URI, Unix or macOS home-directory path or Windows drive path (also covered by `tests/test_rpr003_portability.py` and `tools/validate_repo.py`).
- Not changed: press treatment, B2, component SVGs, editorial content.

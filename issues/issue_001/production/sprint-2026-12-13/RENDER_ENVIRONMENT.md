# Render environment for the Issue 001 proofs (2026-12-13)

Authorized by HQ for the isolated Claude cloud computer only (`directives/HQ_PROOF_TOOL_INSTALL_AUTHORIZATION.md`).
Full record with checksums: `render_environment.json`. Logs: `logs/`.

## Installed

| Tool | Version | Where |
|---|---|---|
| Playwright (Python) | 1.66.0 | `venv-proof` (in the cloud home folder), a venv of the system Python 3.13.18 with system packages visible |
| fontTools | 4.69.1 | same venv |

The repo has no requirements file or project venv; its tools run on the system Python, so the venv only adds these two
packages on top of it.

## Blocked: Chromium

Playwright 1.66.0 needs Chrome for Testing 160.0.8195.19 (Playwright Chromium build v1259). This cloud computer is set
up to refuse browser downloads: `PLAYWRIGHT_DOWNLOAD_HOST=http://127.0.0.1:1`, `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1`, and
the browser folder `PLAYWRIGHT_BROWSERS_PATH` is empty. The download ends with `ECONNREFUSED
127.0.0.1:1`. That setting is deliberate, so Production did not look for Chromium elsewhere.

Consequence: no page could be rendered, so there are no PNG or PDF proofs, no pixel difference evidence for Front Page
v004 and no ten-page proof yet. Everything that does not need a browser was run. Before the download failed, `playwright
install --with-deps` added Chromium's system libraries through apt; without a browser they do nothing.

To unblock: run the rebuild commands in `README.md` on a machine where Playwright's Chromium can be installed, or in
this environment if its browser-download setting is changed by whoever administers it.

## Fonts

`fetch_fonts.py` ran (google/fonts at `97b86ff6`, 2026-12-11) but today's subsets differ from the ones embedded in every
committed page (all 13 committed production HTML files agree with each other). The proofs use the committed subsets,
decoded from Front Page v003, so a fresh v003 build equals the committed v003 byte for byte. Their SHA-256 values are in
`render_environment.json`. A future render should use the same subsets, or the comparisons against committed pages
will differ in type rendering.

## Suites

- pytest: 52 passed, 1 failed (`test_rpr003_portability`: no Chromium), `test_press_treatment` not collected (scipy,
  not in the authorization).
- Validators passing: repo, Puzzle Dojo, UP-019, Front Page v001/v002/v003, editorial inventory, Page 4 selection,
  Pages 5 to 10 content, puzzle functional 67/67, puzzle original 39/39, art intake. Blocked: puzzle styled (scipy).
- Sprint checks: bindings, art HTML, v004 HTML and protected assets PASS; both pixel checks SKIPPED (not rendered).

## 2026-12-13T23:08Z: re-check after HQ's rendering-blocker authorization

HQ authorized restricted access to Playwright's official browser-distribution endpoints
(`directives/HQ_RENDERING_BLOCKER_AUTHORIZATION.md`). An authorization does not change this cloud computer's network
setup, and Production cannot open it from inside. Re-checked before any retry: `PLAYWRIGHT_DOWNLOAD_HOST` is still
`http://127.0.0.1:1`, `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD` is still `1` and its browser folder (`PLAYWRIGHT_BROWSERS_PATH`) is still empty. Because
nothing changed, the browser install was not run again and no other source was tried.

**Environmental limitation:** this environment does not allow Playwright's Chromium (Chrome for Testing 160.0.8195.19,
build v1259) to be installed. Enabling it needs whoever administers the environment's network setup; it cannot be
done from this session. Until then, the proofs need another machine that can install Playwright's Chromium from its
official source. Use the committed font subsets listed in `render_environment.json` there too.

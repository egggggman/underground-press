# RPR status (UP-019 sec.11)

## RPR-001 (latin-subset fonts): preserved, not reopened
The implementation is unchanged. Clean-download verification **cannot run in this environment**: the sandbox allowlist blocks the font hosts (limitation retained). Exact command for a networked machine:

    python templates/newspaper-pages/fetch_fonts.py && python -m pytest tests/test_rpr001_font_rebuild.py -q

Expected: fonts re-fetched, rebuilt masters embed only latin subsets, test passes. Result to be recorded by whoever runs it.

## RPR-002 (isolated grain experiment): preserved, not promoted
Isolated-stream grain cut visible changes from 64.2 percent to 0.21 percent (UP-018). Comparable visual evidence for later paper/ink calibration: `tools/experiments/press_grain_isolation/comparison_up019/` (production vs isolated crops of the same regions, side by side). The experiment is NOT part of the production treatment.

## RPR-003 (portable paths): accepted, not reopened
`tools/check_html_portability.py` and `tests/test_rpr003_portability.py` pass unchanged.

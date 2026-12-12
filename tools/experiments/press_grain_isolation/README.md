# RPR-002: isolated deterministic press-grain experiment

**Status: experiment only.** Nothing imports this; `press_treatment.py` (B2 and every comparison sample) is unchanged. A revised treatment must not be promoted without HQ visual approval.

Problem (UP-017): `treat()` draws a content-dependent number of random values at the paper-flatten step from the shared RNG, so any edit that changes the paper-mask pixel count re-rolls all later grain across the whole page.

Experiment: `press_treatment_isolated.py` is a one-line patched copy that gives that step its own stream. `run_experiment.py` treats a synthetic page and a copy with a small edit with both versions and reports changed-pixel counts, locality, and that the two versions differ visually only by grain realisation (mean abs diff), plus the result is written to `RESULT.md`.

    python tools/experiments/press_grain_isolation/run_experiment.py

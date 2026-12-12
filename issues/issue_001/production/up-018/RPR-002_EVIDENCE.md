# RPR-002 evidence: isolated deterministic press-grain experiment (NOT promoted)

- Location: `tools/experiments/press_grain_isolation/` (patched copy `press_treatment_isolated.py`, `run_experiment.py`, `RESULT.md`). Nothing imports it; `templates/newspaper-pages/press_treatment.py`, the B2 (`restrained_b2`) treatment and every comparison sample are unchanged.
- Change under test: the paper-flatten sample draws from its own RNG stream (`seed + 7919`) instead of the shared one.
- Result on Page 7 with a 240x60 px ink block added to bare paper: production treatment changes 64.2% of pixels by more than 4/255 (98.5% by any amount); the isolated copy changes **0.21%** (14,328 px) by more than 4/255 (18.2% by any amount, i.e. sub-visible ±1-4 tone adjustments from the global paper-tone fit).
- Conclusion: the shared-stream draw is the dominant cause of the whole-page grain re-roll. Remaining sub-visible tone drift comes from the global paper-tone/vignette fit and could be isolated further in a later experiment.
- Not done: no revised treatment is applied to any page; promotion requires HQ visual approval (the isolated grain realisation differs from B2's by a mean of 8/255 on the unedited page, so it is a visible change of grain pattern, not an invisible refactor).

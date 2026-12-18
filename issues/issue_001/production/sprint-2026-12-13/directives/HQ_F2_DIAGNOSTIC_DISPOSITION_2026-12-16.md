<!-- Verbatim HQ directive as pasted by Nick in the project chat, 2026-12-16 23:18Z, with Issue001_F2_diagnostic_evidence.zip
     (sha256 a328b2e6a83f48146814e2062cbe46eace944c3f1c275aba65ec9c3e339f5f80, unzipped unchanged; now at issues/issue_001/windows-evidence/f2_dedfb71_red/). -->
# HQ — Issue 001: F2 Diagnostic Disposition

**Controlling checkpoint:** `dedfb71e6954be06c86d35e74d0c954078761c52`

HQ has independently inspected the Windows diagnostic evidence, including the magnified word-search and crossword labels.

## Findings

- Step 11 passed 37 of 38 checks.
- F2 failed exclusively on `16 WORDS · 1 SECRET`.
- Best recognition score: 0.846 against the required 0.900.
- Both numbers are visibly present.
- The proposed W → VV substitution is unsupported.
- The crossword's initial T is visibly present despite being omitted by OCR.
- Both inspected labels exhibit extremely tight lower vertical spacing.

## Authorization

Investigate the shared panel-header typography, baseline positioning, cream-label boundaries and OCR crop geometry.

Determine whether glyphs are clipped, touching the label boundary, or merely being misrecognized.

If a visual defect is established, prepare a minimal, versioned spacing correction with before-and-after evidence.

If the source lettering is sound, investigate narrowly scoped OCR preprocessing improvements that preserve meaningful character recognition.

## Restrictions

- Retain the 0.900 threshold.
- Do not introduce speculative character substitutions.
- Preserve puzzle content, solving geometry, artwork and historical outputs.
- Preserve all previous failed-run evidence.
- Do not modify the existing Windows checkout.
- No full production rerender until HQ reviews the focused correction.
- No merges or publication.

## Required return

Provide the root-cause determination, actual-size and magnified comparisons, focused F2 results for all five labels, regression evidence, exact changed paths and proposed checkpoint.

Record the failed Git status snapshot writes as an evidence limitation. The current status snapshot is available, but the original before/after comparison was not completed.

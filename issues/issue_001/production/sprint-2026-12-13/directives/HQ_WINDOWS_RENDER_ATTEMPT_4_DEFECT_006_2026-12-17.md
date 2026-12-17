<!-- Verbatim HQ directive as Nick pasted it in the Issue 001 channel, 2026-12-17T01:09:43Z (Nick's Windows log included). Saved by Production; not edited. -->

# HQ — Windows Render Attempt 4: Defect 006

**Checkpoint:** `6a8e9fa4e68a83a3ce0aba0a01ee0542969f1794`

**Checkout:** `C:\up-pr48c`

**Run:** `run-20261216-195941`

## Results accepted

- Steps 00–11 passed.
- All eight sprint validation groups passed.
- Repository validation passed.
- Puzzle Dojo validation passed 38/38.
- Regression suite: 149 passed, 1 failed.

All five previous defects passed their targeted gates during this production run.

## New blocker

Step 12 failed because `reportlab` is missing from the Windows virtual environment.

Failing test: `tests/test_tooling.py::ToolingTests::test_component_builder_import_has_no_output_side_effect`

## Authorization

1. Determine the appropriate pinned ReportLab version from the established development environment.
2. Audit the complete dependency requirements for all remaining production steps.
3. Correct the Windows dependency specification and preflight coverage.
4. Provide a focused verification procedure.
5. Determine whether the existing Windows run can safely resume without repeating successful rendering steps or compromising final integrity.
6. Return exact commands, changed paths and any proposed checkpoint for HQ acceptance.

Prefer a validated continuation over another complete render if the integrity requirements permit it.

## Restrictions

Preserve the failed-run evidence and existing generated outputs.

No test exclusions, validator weakening, artwork changes, editorial revisions, puzzle changes, merges or publication.

Steps 13–14 remain mandatory.

```
S C:\up-pr48c> $Commit = "6a8e9fa4e68a83a3ce0aba0a01ee0542969f1794"
PS C:\up-pr48c>
PS C:\up-pr48c> $V005Fit = "C:\up\issues\issue_001\production\page-1-portland\v005\issue_001_page_1_portland_candidate_v005.fit.json"
PS C:\up-pr48c>
PS C:\up-pr48c> $Runner = "issues\issue_001\production\sprint-2026-12-13\windows-render\render_issue001.ps1"
PS C:\up-pr48c>
PS C:\up-pr48c> if (Test-Path $V005Fit) {
>>     powershell -NoProfile -ExecutionPolicy Bypass -File $Runner -ExpectCommit $Commit -V005Fit $V005Fit
>> } else {
>>     powershell -NoProfile -ExecutionPolicy Bypass -File $Runner -ExpectCommit $Commit
>> }
== 00_preflight: python tools\render_preflight.py --json issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-20261216-195941\preflight.json
   PASS  tesseract on PATH: found
   PASS  git tracked files clean: clean
   PASS  core.autocrlf not true: false
   PASS  committed HTML uses LF: all LF
   PASS  sprint HTML matches recorded SHA-256: 16 match
   NOTE  font subsets restored: Bangers-Regular-latin.woff, BebasNeue-Regular-latin.woff, PTSerif-Regular-latin.woff, PTSerif-Bold-latin.woff, PTSerif-Italic-latin.woff, PTSansNarrow-Regular-latin.woff, PTSansNarrow-Bold-latin.woff
   PASS  repository path short: 11 characters
   preflight PASSED
== 01_restore_fonts: python tools\lf_run.py tools\restore_committed_font_subsets.py
   OK   Bangers-Regular-latin.woff ad2b838042085f54c0f9732960052df067a5c20737d3c06c41606e7eb1792a7a
   OK   BebasNeue-Regular-latin.woff 6eab49e2060725f4afb2c0b44643961e9efa895536c4e122dc53ecd537bf0d0e
   OK   PTSerif-Regular-latin.woff 2c81b687df0eb0e107659ee4be9fea43612a72b63d77cb01572d935fb17a2cc9
   OK   PTSerif-Bold-latin.woff 19801a25ecabde0b5a4774f6286df9a2a303f57926e829972f71845863b3dd72
   OK   PTSerif-Italic-latin.woff d29f05674ebb2b0a0b888662003495105d9965e9142d5f8b617ab345c010a89a
   OK   PTSansNarrow-Regular-latin.woff fcb4054d088ac10f802847ffa5f8c8ae5059a786171a21a70e80268ddbf2d2b6
   OK   PTSansNarrow-Bold-latin.woff 856d409fd8933b714e94be3e755c222ec5e39399113335db78d0e9630b3658e9
== 02_page1_v004: python tools\lf_run.py templates\newspaper-pages\press_page1_v004.py
   fitted zones 13 overflowing 0 {'modules': 24, 'occupancy': 0.92, 'type_scales': 11}
== 03_v003_baseline: python tools\lf_run.py tools\build_sprint_proof.py v003-baseline
   fresh v003 -> issues\issue_001\production\sprint-2026-12-13\front-page-v004\_generated\fresh_v003_same_environment.png 65512b076b6dce6b6fc8eb52ee883abe5b666ffe041124309ea7fbc680f4e1e0
== 04_v004_evidence: python tools\lf_run.py tools\build_sprint_proof.py evidence
     ]
    },
    "sha256": {
     "committed_v003": "d7434ec569ab6342e442043819610f61be2aa2780cf18ed78bbc4e3549ff76c5",
     "fresh_v003": "65512b076b6dce6b6fc8eb52ee883abe5b666ffe041124309ea7fbc680f4e1e0",
     "v004": "f620ff59de2ebf066dfe3f404565ae19063a19c54ede96db871c5a363f8abe61"
    }
   }
== 05_art_pages: python tools\lf_run.py templates\newspaper-pages\press_pages_art_up020.py --with-baseline
   3 AD-P03-01 v003 -> issues\issue_001\production\sprint-2026-12-13\pages\issue_001_page_3_neighborhood_watch_art_candidate_up020.html (checksum verified)
      overflowing zones: 0
   5 AD-P05-01 v001 -> issues\issue_001\production\sprint-2026-12-13\pages\issue_001_page_5_arts_music_entertainment_art_candidate_up020.html (checksum verified)
      overflowing zones: 0
   6 AD-P06-01 v001 -> issues\issue_001\production\sprint-2026-12-13\pages\issue_001_page_6_business_neighborhood_life_art_candidate_up020.html (checksum verified)
      overflowing zones: 0
   7 AD-P07-01 v001 -> issues\issue_001\production\sprint-2026-12-13\pages\issue_001_page_7_community_classifieds_art_candidate_up020.html (checksum verified)
      overflowing zones: 0
== 05a_page1_v006: python tools\lf_run.py templates\newspaper-pages\press_page1_v006.py
   fitted zones 13 overflowing 0 {'modules': 24, 'occupancy': 0.92, 'type_scales': 11}
== 05a1_page1_v006_fit: python tools\check_page1_v006_fit.py
   Front Page v006 fit: 13 zones, 0 overflowing, AROUND THE BLOCK 8.28pt (fill 1.01)
== 05b_candidate_pages: python tools\lf_run.py templates\newspaper-pages\build_candidate_hq20261214.py
   5 -> issues\issue_001\production\candidate-2026-12-14\pages\issue_001_page_5_arts_music_entertainment_candidate_hq20261214.html
      overflowing zones: 0
   6 -> issues\issue_001\production\candidate-2026-12-14\pages\issue_001_page_6_business_neighborhood_life_candidate_hq20261214.html
      overflowing zones: 0
   7 -> issues\issue_001\production\candidate-2026-12-14\pages\issue_001_page_7_community_classifieds_candidate_hq20261214.html
      overflowing zones: 0
   10 -> issues\issue_001\production\candidate-2026-12-14\pages\issue_001_page_10_back_page_candidate_hq20261214.html
      overflowing zones: 0
== 05c_art_pages_9_10: python tools\lf_run.py templates\newspaper-pages\build_candidate_art20261214.py
   9 -> issues\issue_001\production\candidate-2026-12-14\pages\issue_001_page_9_puzzle_dojo_styled_candidate_art20261214.html
      press composition written (profile stronger)
   10 -> issues\issue_001\production\candidate-2026-12-14\pages\issue_001_page_10_back_page_candidate_art20261214.html
      overflowing zones: 0
== 06_page10: python tools\lf_run.py templates\newspaper-pages\build_pages_5_10.py 10
   page 10: 7 fitted zones, overflowing: 0, metrics {'modules': 15, 'occupancy': 0.919, 'type_scales': 9}
                                          13.0pt fill=1
      COLLECTOR                           13.0pt fill=1
      THE BENCH IS TRANSIT                12.0pt fill=1
      THE READER POLL                     12.0pt fill=1
      FIELD NOTES: READING A HARBOR CAP   12.0pt fill=1
      LAST WORD FROM THE READERS          12.0pt fill=1
                                           9.5pt fill=1
== 07_pages8_9_press: python tools\lf_run.py tools\compose_press_fresh.py --profile stronger --pages 8,9
   page 8 stronger done (preview -> issue_001_page_8_puzzle_dojo_styled.preview.jpg in _generated)
   page 9 stronger done (preview -> issue_001_page_9_puzzle_dojo_styled.preview.jpg in _generated)
   historical previews unchanged
== 07a_playtest_v2: python tools\lf_run.py templates\puzzle-dojo\original-v1\build_pack.py --out issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14
   built C:\up-pr48c\issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14
== 08_sprint_checks: python tools\lf_run.py tools\sprint_2026_12_13_checks.py --require-art20261214 --json issues\issue_001\production\sprint-2026-12-13\validation.json
   art_html     PASS
   v004_html    PASS
   protected    PASS
   candidate_hq20261214 PASS
   candidate_art20261214 PASS
   v004_pixels  PASS
   art_pixels   PASS
   art20261214_pixels PASS
== 09_page1_guard: python tools\validate_page1_candidate.py --v003
   Portland Front Page candidate v003 valid; Golden Image checksum unchanged; index matches the ten-page map; no date; no GAP tags
== 09a_page1_v006: python tools\validate_page1_candidate.py --v006
   Portland Front Page candidate v006 valid; Golden Image checksum unchanged; index matches the ten-page map; no date; no GAP tags
== 09b_candidate_copy: python tools\validate_pages_5_10_content.py --candidate
   verbatim check passed (candidate 2026-12-14): 48 inventory item uses across 5 page records; no raw placeholders printed
== 09c_candidate_art_copy: python tools\validate_pages_5_10_content.py --candidate-art
   verbatim check passed (candidate 2026-12-14, art integration): 48 inventory item uses across 5 page records; no raw placeholders printed
== 10_validate_repo: python tools\validate_repo.py
     },
     "total": 249,
     "unique_ids": 249,
     "errors": []
   }
   Puzzle Dojo validation passed: 19 zones, 19 linked assets, 5 immutable puzzle sources. Golden skin: 20 zones (1 added), 20 assets.
   Parsed 130 JSON files and 111 SVG/XML files.
   Repository validation passed.
== 11_puzzle_styled: python tools\lf_run.py tools\validate_puzzle_styled.py
   38/38 checks passed
== 12_pytest: python -m pytest -q -p no:cacheprovider
       from pathlib import Path
   >   from reportlab.pdfgen import canvas
   E   ModuleNotFoundError: No module named 'reportlab'

   scripts\build_component_library.py:3: ModuleNotFoundError
   =========================== short test summary info ===========================
   FAILED tests/test_tooling.py::ToolingTests::test_component_builder_import_has_no_output_side_effect
   1 failed, 149 passed in 151.96s (0:02:31)
Step '12_pytest' failed with exit code 1. Logs: issues\issue_001\production
\sprint-2026-12-13\windows-render\generated\run-20261216-195941
At C:\up-pr48c\issues\issue_001\production\sprint-2026-12-13\windows-render
\render_issue001.ps1:53 char:9
+         throw "Step '$Name' failed with exit code $($p.ExitCode). Log ...
+         ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : OperationStopped: (Step '12_pytest...2026121
   6-195941:String) [], RuntimeException
    + FullyQualifiedErrorId : Step '12_pytest' failed with exit code 1. Lo
   gs: issues\issue_001\production\sprint-2026-12-13\windows-render\gener
  ated\run-20261216-195941

PS C:\up-pr48c>
PS C:\up-pr48c>
```

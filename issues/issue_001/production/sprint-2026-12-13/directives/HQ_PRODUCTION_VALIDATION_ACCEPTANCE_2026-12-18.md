<!-- Verbatim HQ directive as Nick pasted it in the Issue 001 channel, 2026-12-18T01:01:09Z (Nick's Windows log included). Saved by Production; not edited. -->

# HQ — Issue 001 Production Validation Acceptance

**Status: GREEN — Windows production validation complete**

**Accepted checkpoint:** `8cd0d7d2ce598b0e627cd324f3fed12dbe659bdc`

**Workstation:** `C:\up-pr48c`

**Original run:** `run-20261216-195941`

**Successful continuation:** `run-20261217-195120-resume`

## Accepted results

- Package checksum PASS.
- All eight pinned dependencies verified.
- Resume continuity before PASS.
- All eight sprint validation groups PASS.
- Original validation reproduced byte-for-byte.
- Repository validation PASS.
- Puzzle Dojo validation 38/38.
- Regression suite 174/174.
- All three ten-page proofs assembled.
- Resume continuity after PASS.
- Final integrity PASS.

HQ accepts the reported Windows execution results and Defect 006 correction. All six known Windows production defects have passed their production gates.

## Authorized next actions

1. Provide exact Windows evidence packaging and transfer instructions.
2. Preserve both run folders, original failure evidence and successful continuation evidence.
3. Verify the final proof PDFs, manifests, checksums, contact sheets and puzzle playtest materials.
4. Audit all tracked changes, including the generated Seagullotine SVG.
5. Update the Closure Register and production handoff.
6. Prepare the checksum-bound ten-page candidate for HQ visual acceptance.
7. Prepare actual-size physical prototype and human puzzle playtesting instructions.

## Restrictions

- No additional rendering unless a material defect requires it.
- No speculative artwork or editorial revisions.
- No deletion of historical evidence.
- No merges or publication.
- Visual acceptance and physical print approval remain separate gates.

The project now transitions from technical production validation to newspaper proof review.

```
PS C:\up-pr48c> $Zip = "$env:USERPROFILE\Downloads\Issue001_defect006_resume_package_8cd0d7d.zip"
PS C:\up-pr48c> $ExpectedZip = "ffa3d5359cb779466d0ab07246887033364d5ab1002000e8d74e56e21a1ee278"
PS C:\up-pr48c>
PS C:\up-pr48c> if ((Get-FileHash $Zip -Algorithm SHA256).Hash.ToLower() -ne $ExpectedZip) {
>>     throw "Package checksum mismatch. Stop."
>> }
PS C:\up-pr48c>
PS C:\up-pr48c> "Package checksum PASS"
Package checksum PASS
PS C:\up-pr48c> Set-Location C:\up-pr48c
PS C:\up-pr48c>
PS C:\up-pr48c> $Commit = "8cd0d7d2ce598b0e627cd324f3fed12dbe659bdc"
PS C:\up-pr48c>
PS C:\up-pr48c> git status --porcelain |
>>     Set-Content -Encoding UTF8 "$env:USERPROFILE\Downloads\up-pr48c-status-before-resume.txt"
PS C:\up-pr48c>
PS C:\up-pr48c> git fetch origin issue-001/up020-historical-pin-2026-12-15
remote: Enumerating objects: 32, done.
remote: Counting objects: 100% (32/32), done.
remote: Compressing objects: 100% (7/7), done.
remote: Total 19 (delta 11), reused 19 (delta 11), pack-reused 0 (from 0)
Unpacking objects: 100% (19/19), 20.79 KiB | 367.00 KiB/s, done.
From https://github.com/egggggman/underground-press
 * branch            issue-001/up020-historical-pin-2026-12-15 -> FETCH_HEAD
   6a8e9fa..8cd0d7d  issue-001/up020-historical-pin-2026-12-15 -> origin/issue-001/up020-historical-pin-2026-12-15
PS C:\up-pr48c> git checkout --detach $Commit
M       issues/issue_001/production/pages-5-10/issue_001_page_10_back_page.fit.json
M       issues/issue_001/production/pages-5-10/issue_001_page_10_back_page.preview.jpg
M       templates/newspaper-pages/components-art20261214/seagullotine-panel.ap005.svg
Previous HEAD position was 6a8e9fa Issue 001: record HQ F2 acceptance, keep Windows evidence out of the production tree
HEAD is now at 8cd0d7d Windows Proof Defect 006: pin reportlab, check every package, resume at step 12
PS C:\up-pr48c>
PS C:\up-pr48c> if ((git rev-parse HEAD).Trim() -ne $Commit) {
>>     throw "Wrong checkpoint. Stop."
>> }
PS C:\up-pr48c>
PS C:\up-pr48c> git status --porcelain
 M issues/issue_001/production/pages-5-10/issue_001_page_10_back_page.fit.json
 M issues/issue_001/production/pages-5-10/issue_001_page_10_back_page.preview.jpg
 M templates/newspaper-pages/components-art20261214/seagullotine-panel.ap005.svg
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_10_back_page_candidate_art20261214.fit.json
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_10_back_page_candidate_art20261214.preview.jpg
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_10_back_page_candidate_hq20261214.fit.json
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_10_back_page_candidate_hq20261214.preview.jpg
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_2_city_beat_candidate_hq20261214.fit.json
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_2_city_beat_candidate_hq20261214.preview.jpg
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_3_neighborhood_watch_candidate_hq20261214.fit.json
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_3_neighborhood_watch_candidate_hq20261214.preview.jpg
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_5_arts_music_entertainment_candidate_hq20261214.fit.json
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_5_arts_music_entertainment_candidate_hq20261214.preview.jpg
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_6_business_neighborhood_life_candidate_hq20261214.fit.json
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_6_business_neighborhood_life_candidate_hq20261214.preview.jpg
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_7_community_classifieds_candidate_hq20261214.fit.json
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_7_community_classifieds_candidate_hq20261214.preview.jpg
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_9_puzzle_dojo_styled_candidate_art20261214.fit.json
?? issues/issue_001/production/candidate-2026-12-14/pages/issue_001_page_9_puzzle_dojo_styled_candidate_art20261214.preview.jpg
?? issues/issue_001/production/page-1-portland/v004/issue_001_page_1_portland_candidate_v004.fit.json
?? issues/issue_001/production/page-1-portland/v004/issue_001_page_1_portland_candidate_v004.pdf
?? issues/issue_001/production/page-1-portland/v004/issue_001_page_1_portland_candidate_v004.png
?? issues/issue_001/production/page-1-portland/v004/issue_001_page_1_portland_candidate_v004.preview.jpg
?? issues/issue_001/production/page-1-portland/v006/issue_001_page_1_portland_candidate_v006.fit.json
?? issues/issue_001/production/page-1-portland/v006/issue_001_page_1_portland_candidate_v006.pdf
?? issues/issue_001/production/page-1-portland/v006/issue_001_page_1_portland_candidate_v006.png
?? issues/issue_001/production/page-1-portland/v006/issue_001_page_1_portland_candidate_v006.preview.jpg
?? issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14/ANSWER_KEYS.pdf
?? issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14/PLAYTEST_PACK.pdf
?? issues/issue_001/production/sprint-2026-12-13/front-page-v004/
?? issues/issue_001/production/sprint-2026-12-13/pages/issue_001_page_3_neighborhood_watch_art_candidate_up020.fit.json
?? issues/issue_001/production/sprint-2026-12-13/pages/issue_001_page_3_neighborhood_watch_art_candidate_up020.preview.jpg
?? issues/issue_001/production/sprint-2026-12-13/pages/issue_001_page_5_arts_music_entertainment_art_candidate_up020.fit.json
?? issues/issue_001/production/sprint-2026-12-13/pages/issue_001_page_5_arts_music_entertainment_art_candidate_up020.preview.jpg
?? issues/issue_001/production/sprint-2026-12-13/pages/issue_001_page_6_business_neighborhood_life_art_candidate_up020.fit.json
?? issues/issue_001/production/sprint-2026-12-13/pages/issue_001_page_6_business_neighborhood_life_art_candidate_up020.preview.jpg
?? issues/issue_001/production/sprint-2026-12-13/pages/issue_001_page_7_community_classifieds_art_candidate_up020.fit.json
?? issues/issue_001/production/sprint-2026-12-13/pages/issue_001_page_7_community_classifieds_art_candidate_up020.preview.jpg
?? issues/issue_001/production/sprint-2026-12-13/validation.json
PS C:\up-pr48c> $Requirements = "issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt"
PS C:\up-pr48c>
PS C:\up-pr48c> .venv\Scripts\python.exe -m pip install -r $Requirements
Requirement already satisfied: playwright==1.66.0 in .\.venv\Lib\site-packages (from -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 7)) (1.66.0)
Requirement already satisfied: pillow==13.0.0 in .\.venv\Lib\site-packages (from -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 8)) (13.0.0)
Requirement already satisfied: numpy==2.5.3 in .\.venv\Lib\site-packages (from -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 9)) (2.5.3)
Requirement already satisfied: scipy==1.18.1 in .\.venv\Lib\site-packages (from -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 10)) (1.18.1)
Requirement already satisfied: pytest==9.1.1 in .\.venv\Lib\site-packages (from -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 11)) (9.1.1)
Requirement already satisfied: fonttools==4.69.1 in .\.venv\Lib\site-packages (from -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 12)) (4.69.1)
Collecting reportlab==5.0.1 (from -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 13))
  Downloading reportlab-5.0.1-py3-none-any.whl.metadata (1.6 kB)
Collecting charset-normalizer==3.5.1 (from -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 14))
  Downloading charset_normalizer-3.5.1-cp313-cp313-win_amd64.whl.metadata (46 kB)
Requirement already satisfied: greenlet<4.0.0,>=3.1.1 in .\.venv\Lib\site-packages (from playwright==1.66.0->-r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 7)) (3.5.6)
Requirement already satisfied: colorama>=0.4 in .\.venv\Lib\site-packages (from pytest==9.1.1->-r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 11)) (0.4.6)
Requirement already satisfied: iniconfig>=1.0.1 in .\.venv\Lib\site-packages (from pytest==9.1.1->-r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 11)) (2.3.1)
Requirement already satisfied: packaging>=22 in .\.venv\Lib\site-packages (from pytest==9.1.1->-r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 11)) (26.4)
Requirement already satisfied: pluggy<2,>=1.5 in .\.venv\Lib\site-packages (from pytest==9.1.1->-r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 11)) (1.7.0)
Requirement already satisfied: pygments>=2.7.2 in .\.venv\Lib\site-packages (from pytest==9.1.1->-r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt (line 11)) (2.21.0)
Downloading reportlab-5.0.1-py3-none-any.whl (2.0 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 2.0/2.0 MB 19.8 MB/s  0:00:00
Downloading charset_normalizer-3.5.1-cp313-cp313-win_amd64.whl (199 kB)
Installing collected packages: charset-normalizer, reportlab
Successfully installed charset-normalizer-3.5.1 reportlab-5.0.1
PS C:\up-pr48c>
PS C:\up-pr48c> .venv\Scripts\python.exe tools\render_preflight.py --resume
PASS  python 3.13: 3.13.15
PASS  package playwright==1.66.0: 1.66.0 (must be 1.66.0)
PASS  package pillow==13.0.0: 13.0.0 (must be 13.0.0)
PASS  package numpy==2.5.3: 2.5.3 (must be 2.5.3)
PASS  package scipy==1.18.1: 1.18.1 (must be 1.18.1)
PASS  package pytest==9.1.1: 9.1.1 (must be 9.1.1)
PASS  package fonttools==4.69.1: 4.69.1 (must be 4.69.1)
PASS  package reportlab==5.0.1: 5.0.1 (must be 5.0.1)
PASS  package charset-normalizer==3.5.1: 3.5.1 (must be 3.5.1)
PASS  chromium installed for this Playwright: chrome.exe
PASS  tesseract on PATH: found
PASS  no tracked HTML changed (resume): none
PASS  core.autocrlf not true: false
PASS  committed HTML uses LF: all LF
PASS  sprint HTML matches recorded SHA-256: 16 match
PASS  font subsets restored: 7 match
PASS  repository path short: 11 characters
preflight PASSED
PS C:\up-pr48c>
PS C:\up-pr48c> if ($LASTEXITCODE -ne 0) {
>>     throw "Resume preflight failed. Stop."
>> }
PS C:\up-pr48c> $Runner = "issues\issue_001\production\sprint-2026-12-13\windows-render\render_issue001.ps1"
PS C:\up-pr48c>
PS C:\up-pr48c> $FailedRun = "issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-20261216-195941"
PS C:\up-pr48c>
PS C:\up-pr48c> powershell -NoProfile -ExecutionPolicy Bypass -File $Runner -ExpectCommit $Commit -ResumeRun $FailedRun
== R0_continuity_before: python tools\check_resume_continuity.py before --run C:\up-pr48c\issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-20261216-195941 --log issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-20261217-195120-resume --expect-commit 8cd0d7d2ce598b0e627cd324f3fed12dbe659bdc
   PASS head_is_expected_commit
   PASS rendering_inputs_unchanged
   PASS steps_01_to_11_logged
   PASS stopped_at_step_12
   PASS failed_run_did_not_finish
   PASS no_output_written_after_failed_run
   PASS validation_json_present
   continuity before PASSED
== R00_preflight_resume: python tools\render_preflight.py --resume --json issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-20261217-195120-resume\preflight.json
   PASS  tesseract on PATH: found
   PASS  no tracked HTML changed (resume): none
   PASS  core.autocrlf not true: false
   PASS  committed HTML uses LF: all LF
   PASS  sprint HTML matches recorded SHA-256: 16 match
   PASS  font subsets restored: 7 match
   PASS  repository path short: 11 characters
   preflight PASSED
== 08_sprint_checks: python tools\lf_run.py tools\sprint_2026_12_13_checks.py --require-art20261214 --json issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-20261217-195120-resume\validation.json
   art_html     PASS
   v004_html    PASS
   protected    PASS
   candidate_hq20261214 PASS
   candidate_art20261214 PASS
   v004_pixels  PASS
   art_pixels   PASS
   art20261214_pixels PASS
== R08_validation_compare: python tools\check_resume_continuity.py validation --log issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-20261217-195120-resume
   PASS rerun_present
   PASS original_present
   PASS byte_identical
   PASS every_check_passed
   continuity validation PASSED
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
   ........................................................................ [ 41%]
   ........................................................................ [ 82%]
   ..............................                                           [100%]
   174 passed in 153.59s (0:02:33)
== 13_ten_page_proof: python tools\lf_run.py tools\build_sprint_proof.py proof
   proof -> issues\issue_001\production\sprint-2026-12-13\proof\_generated\issue_001_ten_page_proof_sprint_2026_12_13.pdf
== 13a_proof_2026_12_14: python tools\lf_run.py tools\build_sprint_proof.py proof-hq20261214
   proof -> issues\issue_001\production\candidate-2026-12-14\proof\_generated\issue_001_ten_page_proof_candidate_2026_12_14.pdf
== 13b_proof_art_2026_12_14: python tools\lf_run.py tools\build_sprint_proof.py proof-art20261214
   proof -> issues\issue_001\production\candidate-2026-12-14\proof-art20261214\_generated\issue_001_ten_page_proof_candidate_art_2026_12_14.pdf
== R13_continuity_after: python tools\check_resume_continuity.py after --log issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-20261217-195120-resume
   PASS steps_01_to_11_outputs_unchanged
   PASS no_new_files_outside_proof_folders
   PASS proof_files_written
   continuity after PASSED
== 14_integrity: python tools\check_windows_run_integrity.py --json issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-20261217-195120-resume\integrity.json --expect-commit 8cd0d7d2ce598b0e627cd324f3fed12dbe659bdc
   PASS v006_html_matches_record
   PASS no_tracked_html_changed
   PASS up020_unchanged:issue_001_page_3_neighborhood_watch_art_candidate_up020.html
   PASS up020_unchanged:issue_001_page_5_arts_music_entertainment_art_candidate_up020.html
   PASS up020_unchanged:issue_001_page_6_business_neighborhood_life_art_candidate_up020.html
   PASS up020_unchanged:issue_001_page_7_community_classifieds_art_candidate_up020.html
   PASS art20261214_pixels_complete
   integrity PASSED

Done. Logs, versions and checksums: issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-20261217-195120-resume
Before committing anything, read RENDER_WINDOWS.md section 6.
PS C:\up-pr48c>
PS C:\up-pr48c> if ($LASTEXITCODE -ne 0) {
>>     throw "Resume failed. Preserve both run folders."
>> }
PS C:\up-pr48c>
PS C:\up-pr48c>

```

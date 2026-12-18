<#
Issue 001 sprint proofs: render on an isolated Windows workstation.
Read RENDER_WINDOWS.md first. Run from the repository root, after setup (section 3 of that file):

    powershell -NoProfile -ExecutionPolicy Bypass -File issues\issue_001\production\sprint-2026-12-13\windows-render\render_issue001.ps1 -ExpectCommit <controlling commit>

It runs the steps of RENDER_HANDOFF.md section 3 in order, stops at the first failure, keeps a log per step and
writes checksums of every output. It never installs, downloads, commits, pushes or merges anything.

Continuing a run that passed steps 00-11 and stopped at step 12 (Windows Proof Defect 006, HQ 2026-12-17):

    ... render_issue001.ps1 -ExpectCommit <controlling commit> -ResumeRun <that run's generated\run-<time> folder>

writes a new run-<time>-resume folder (the failed run's folder is never written), checks continuity (no rendering input
changed since the commit the run rendered, the failed run reached step 12, no output written since), repeats no
rendering step (01-07a), re-runs the checks 08-11
against the existing outputs (step 08's validation.json must come out byte-identical), then runs 12, 13, 13a, 13b,
confirms no step 01-11 output changed, and runs step 14. RENDER_WINDOWS.md section 4a.
Review proofs only: not visual, print or publication approval.
#>
[CmdletBinding()]
param(
    [string]$Python = ".venv\Scripts\python.exe",   # the project venv made in setup
    [switch]$SkipPreflight,                         # only to re-run after a fixed failure; the preflight must pass once
    [string]$V005Fit = "",                          # optional: fit.json of the failed Windows v005 run, to check v006 changed no neighbouring zone
    [string]$ExpectCommit = "",                     # the controlling checkpoint commit (40 hex); the run stops if HEAD is another commit
    [string]$ResumeRun = ""                         # a run folder that passed steps 00-11 and stopped at step 12: continue it (needs -ExpectCommit)
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"
$env:PYTHONUTF8 = "1"              # UTF-8 for files and console output
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONDONTWRITEBYTECODE = "1"

$Root = (& git rev-parse --show-toplevel).Trim()
Set-Location $Root
if ($Root -match "\s") { throw "The repository path contains a space ($Root). Clone it to a short path such as C:\up-pr48b." }
if (-not (Test-Path $Python)) { throw "Python not found at $Python. Run the setup in RENDER_WINDOWS.md section 3." }
$Py = (Resolve-Path $Python).Path
$Head = (& git rev-parse HEAD).Trim()
if ($ExpectCommit -and $Head -ne $ExpectCommit.Trim().ToLower()) {
    throw "HEAD is $Head, not the controlling checkpoint $ExpectCommit. Check out that exact commit (RENDER_WINDOWS.md section 3)."
}

$Resume = [bool]$ResumeRun
if ($Resume) {
    if (-not $ExpectCommit) { throw "-ResumeRun needs -ExpectCommit <controlling commit>." }
    if (-not (Test-Path $ResumeRun -PathType Container)) { throw "Run folder not found: $ResumeRun" }
    $ResumeRun = (Resolve-Path $ResumeRun).Path
}

$Sprint = "issues\issue_001\production\sprint-2026-12-13"
$Out = Join-Path $Sprint "windows-render\generated"           # git-ignored (issues/**/generated/)
$Stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$Log = Join-Path $Out ("run-$Stamp" + $(if ($Resume) { "-resume" } else { "" }))
if (Test-Path $Log) { throw "Log folder $Log already exists; wait a second and run again." }
New-Item -ItemType Directory -Path $Log | Out-Null
"commit $Head`nbranch $((& git rev-parse --abbrev-ref HEAD).Trim())`nexpected $(if ($ExpectCommit) { $ExpectCommit } else { 'not given' })" +
    $(if ($Resume) { "`nresumed_from $ResumeRun`nresume_step 12_pytest" } else { "" }) |
    Set-Content -Encoding utf8 (Join-Path $Log "checkout.txt")

function Invoke-Step {
    param([string]$Name, [string[]]$Arguments)
    $o = Join-Path $Log "$Name.out.log"
    $e = Join-Path $Log "$Name.err.log"
    Write-Host ("== {0}: python {1}" -f $Name, ($Arguments -join " "))
    $p = Start-Process -FilePath $Py -ArgumentList $Arguments -NoNewWindow -Wait -PassThru `
        -RedirectStandardOutput $o -RedirectStandardError $e
    Get-Content $o -Tail 8 | ForEach-Object { Write-Host "   $_" }
    if ($p.ExitCode -ne 0) {
        Get-Content $e -Tail 15 | ForEach-Object { Write-Host "   $_" -ForegroundColor Red }
        throw "Step '$Name' failed with exit code $($p.ExitCode). Logs: $Log"
    }
}

# Resume only: before anything else, check the failed run and record its folder and the outputs (writes only into $Log)
if ($Resume) {
    Invoke-Step "R0_continuity_before" @("tools\check_resume_continuity.py", "before", "--run", $ResumeRun, "--log", $Log, "--expect-commit", $ExpectCommit.Trim().ToLower())
}

# 0. Record versions (pip freeze, Playwright, tesseract), then preflight (reads only)
& $Py -c "import platform; print(platform.python_version(), platform.platform())" | Set-Content -Encoding utf8 (Join-Path $Log "python-version.txt")
& $Py -m pip freeze | Set-Content -Encoding utf8 (Join-Path $Log "pip-freeze.txt")
& $Py -m playwright --version | Set-Content -Encoding utf8 (Join-Path $Log "playwright-version.txt")
try {
    $ErrorActionPreference = "Continue"
    (& tesseract --version 2>&1 | Select-Object -First 1 | Out-String) | Set-Content -Encoding utf8 (Join-Path $Log "tesseract-version.txt")
} catch { "tesseract not found" | Set-Content -Encoding utf8 (Join-Path $Log "tesseract-version.txt") }
finally { $ErrorActionPreference = "Stop" }
if ($Resume) {
    # always runs on a resume: every pinned package (requirements-windows.txt), Chromium, tesseract, recorded HTML
    # checksums, no tracked HTML changed, font subsets present
    Invoke-Step "R00_preflight_resume" @("tools\render_preflight.py", "--resume", "--json", (Join-Path $Log "preflight.json"))
} elseif (-not $SkipPreflight) { Invoke-Step "00_preflight" @("tools\render_preflight.py", "--json", (Join-Path $Log "preflight.json")) }

if (-not $Resume) {

# 3.1 Fonts: restore the subsets embedded in the committed pages (never fetch_fonts.py for these proofs)
Invoke-Step "01_restore_fonts" @("tools\lf_run.py", "tools\restore_committed_font_subsets.py")

# 3.2 Front Page v004 and its difference evidence
Invoke-Step "02_page1_v004"      @("tools\lf_run.py", "templates\newspaper-pages\press_page1_v004.py")
Invoke-Step "03_v003_baseline"   @("tools\lf_run.py", "tools\build_sprint_proof.py", "v003-baseline")
Invoke-Step "04_v004_evidence"   @("tools\lf_run.py", "tools\build_sprint_proof.py", "evidence")

# 3.3 Pages 03, 05, 06, 07 art-integration candidates plus fresh authoritative baselines
# Historical 2026-12-13 candidates: built with the 2026-12-13 copy and checked against render_environment.json before any
# write; a checksum mismatch stops here with nothing written (HQ Windows Proof Defect 002 correction, 2026-12-15).
Invoke-Step "05_art_pages"       @("tools\lf_run.py", "templates\newspaper-pages\press_pages_art_up020.py", "--with-baseline")

# 3.3a Candidate 2026-12-14 (HQ Decisions 13-23): Front Page and Pages 2, 3, 5, 6, 7, 10
# Front Page v006 (HQ Front Page v006 Correction Authorization, 2026-12-15) replaces v005, which overflowed AROUND THE
# BLOCK on the Windows run at 0f12444 (Windows Proof Defect 001). v005 stays in the repository and is not rendered.
Invoke-Step "05a_page1_v006"     @("tools\lf_run.py", "templates\newspaper-pages\press_page1_v006.py")
$FitArgs = @("tools\check_page1_v006_fit.py"); if ($V005Fit) { $FitArgs += @("--v005-fit", (Resolve-Path $V005Fit).Path) }
Invoke-Step "05a1_page1_v006_fit" $FitArgs   # focused v006 acceptance: 13 zones, 0 over, AROUND THE BLOCK >= 8pt
Invoke-Step "05b_candidate_pages" @("tools\lf_run.py", "templates\newspaper-pages\build_candidate_hq20261214.py")
# 3.3b Art integration 2026-12-14 (Acceptances 005 and 004, Collector's File r4): Pages 9 and 10
Invoke-Step "05c_art_pages_9_10" @("tools\lf_run.py", "templates\newspaper-pages\build_candidate_art20261214.py")

# 3.4 Pages 10, 8 and 9 for the ten-page proof (2 and 4 are committed PNGs)
Invoke-Step "06_page10"          @("tools\lf_run.py", "templates\newspaper-pages\build_pages_5_10.py", "10")
# Defect 003 (HQ, 2026-12-15): compose_press.py alone writes its previews over the committed historical previews next to
# the masters; the wrapper runs it unchanged with previews sent to _generated, and stops if a committed preview changed.
Invoke-Step "07_pages8_9_press"  @("tools\lf_run.py", "tools\compose_press_fresh.py", "--profile", "stronger", "--pages", "8,9")
# Puzzle Dojo playtest pack v2 (Decision 23 LAMP clue); original-v1 PDFs stay as the v1 pack
Invoke-Step "07a_playtest_v2"    @("tools\lf_run.py", "templates\puzzle-dojo\original-v1\build_pack.py", "--out", "issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14")
}

# 3.5 Checks
# --require-art20261214: a missing Page 9 or Page 10 comparison input fails this step instead of being skipped
if ($Resume) {
    # the failed run's validation.json stays as it is; the re-run must reproduce it byte for byte from the same outputs
    # (both step 08 lines start at column 1: tests/test_sprint_2026_12_13.py reads the first one)
Invoke-Step "08_sprint_checks"   @("tools\lf_run.py", "tools\sprint_2026_12_13_checks.py", "--require-art20261214", "--json", (Join-Path $Log "validation.json"))
    Invoke-Step "R08_validation_compare" @("tools\check_resume_continuity.py", "validation", "--log", $Log)
} else {
Invoke-Step "08_sprint_checks"   @("tools\lf_run.py", "tools\sprint_2026_12_13_checks.py", "--require-art20261214", "--json", "$Sprint\validation.json")
}
Invoke-Step "09_page1_guard"     @("tools\validate_page1_candidate.py", "--v003")
Invoke-Step "09a_page1_v006"     @("tools\validate_page1_candidate.py", "--v006")
Invoke-Step "09b_candidate_copy" @("tools\validate_pages_5_10_content.py", "--candidate")
Invoke-Step "09c_candidate_art_copy" @("tools\validate_pages_5_10_content.py", "--candidate-art")
Invoke-Step "10_validate_repo"   @("tools\validate_repo.py")
Invoke-Step "11_puzzle_styled"   @("tools\lf_run.py", "tools\validate_puzzle_styled.py")   # never --rebuild
Invoke-Step "12_pytest"          @("-m", "pytest", "-q", "-p", "no:cacheprovider")

# 3.6 Ten-page proof
Invoke-Step "13_ten_page_proof"  @("tools\lf_run.py", "tools\build_sprint_proof.py", "proof")
Invoke-Step "13a_proof_2026_12_14" @("tools\lf_run.py", "tools\build_sprint_proof.py", "proof-hq20261214")
Invoke-Step "13b_proof_art_2026_12_14" @("tools\lf_run.py", "tools\build_sprint_proof.py", "proof-art20261214")

# Checksums of every output, and what changed in git
$Outputs = @(
  "issues\issue_001\production\page-1-portland\v004",
  "issues\issue_001\production\page-1-portland\v006",
  "issues\issue_001\production\candidate-2026-12-14",
  "issues\issue_001\production\puzzle-dojo\playtest-v2-2026-12-14",
  "$Sprint\front-page-v004",
  "$Sprint\pages",
  "$Sprint\proof",
  "issues\issue_001\production\pages-5-10\_generated",
  "issues\issue_001\production\puzzle-dojo\styled-v1\_generated",
  "$Sprint\validation.json"
)
Get-ChildItem -Path $Outputs -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Extension -in ".png", ".pdf", ".jpg", ".json", ".html" } |
    Get-FileHash -Algorithm SHA256 |
    ForEach-Object { "{0}  {1}" -f $_.Hash.ToLower(), (Resolve-Path -Relative $_.Path).TrimStart(".\").Replace("\", "/") } |
    Set-Content -Encoding utf8 (Join-Path $Log "OUTPUT_SHA256.txt")
& git status --porcelain | Set-Content -Encoding utf8 (Join-Path $Log "git-status-after.txt")
& git diff --stat | Set-Content -Encoding utf8 (Join-Path $Log "git-diff-stat-after.txt")
# Resume only: no output of steps 01-11 changed during the resume; new or changed files only in the three proof folders
if ($Resume) { Invoke-Step "R13_continuity_after" @("tools\check_resume_continuity.py", "after", "--log", $Log) }

# 14. Integrity (HQ Windows Proof Continuation, 2026-12-15; reads only): the final ten-page proof's Page 1 is Front
# Page v006, no tracked HTML changed, the four 2026-12-13 UP-020 candidates match their recorded SHA-256, step 08's
# validation.json holds a complete passing art20261214_pixels result (Page 9 untreated comparison, both treated Page 9
# reconstructions, Page 10 comparison), and HEAD is the controlling checkpoint when -ExpectCommit is given. Runs last so the checksums above exist even if it fails.
$IntegrityArgs = @("tools\check_windows_run_integrity.py", "--json", (Join-Path $Log "integrity.json"))
if ($ExpectCommit) { $IntegrityArgs += @("--expect-commit", $ExpectCommit.Trim().ToLower()) }
Invoke-Step "14_integrity" $IntegrityArgs

Write-Host ""
Write-Host "Done. Logs, versions and checksums: $Log"
Write-Host "Before committing anything, read RENDER_WINDOWS.md section 6."

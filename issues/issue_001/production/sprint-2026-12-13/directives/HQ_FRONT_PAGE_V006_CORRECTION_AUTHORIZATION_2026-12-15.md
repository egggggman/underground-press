# HQ — FRONT PAGE v006 CORRECTION AUTHORIZATION (relayed by Nick, 2026-12-15T02:23Z)

Recorded verbatim from Nick's message. Implemented as `../FRONT_PAGE_V006_CORRECTION_2026-12-15.md` section B.

---

# HQ — FRONT PAGE v006 CORRECTION AUTHORIZATION

**Project:** The Underground Press — Issue 001  
**Department:** Production  
**Reference:** Windows Proof Defect 001  
**Disposition:** APPROVED FOR BOUNDED IMPLEMENTATION

HQ accepts the proposed correction for the AROUND THE BLOCK overflow.

## Authorized implementation

Create Front Page v006 as a separate, versioned production candidate derived from v005.

Apply only the proposed scoped CSS rule:

```css
.box[data-name='AROUND THE BLOCK'] .bd .it:last-child{margin-bottom:0}
```

Remove the unnecessary trailing paragraph margin without changing approved editorial wording.

## Preservation requirements

Preserve:

- Every approved word and editorial decision.
- The 8pt minimum type size.
- Existing page geometry and fitting thresholds.
- Artwork, advertisements and banner.
- Front Page versions v001–v005.
- The Golden Image.
- Original Windows failure evidence at commit `0f12444c9de11d8e2bb78c91928f15192e61df25`.

## Production integration

Update only the necessary candidate references, builders, validators, checksum records, closure register and rendering handoff to recognize v006.

Ensure the final ten-page proof uses v006 rather than v005.

Run all available relevant non-browser validation.

Return the exact updated draft PR checkpoint and a corrected Windows rendering handoff.

## Windows acceptance criteria

- 13 fitted zones.
- Zero overflowing zones.
- AROUND THE BLOCK at or above 8pt.
- Approved wording unchanged.
- Protected artwork and advertisements unchanged.
- No unintended changes to neighbouring content.
- All subsequent prescribed production validators pass.

Preserve the original failed Windows run. Use a separate isolated checkout for the corrected candidate.

After the focused v006 verification passes, proceed through the complete authorized rendering and validation sequence, stopping at any new failure.

Do not repeat dependency installation unnecessarily.

No Windows security changes, new artwork, redesign, relaxed thresholds, merges or publication.

The next deliverable remains The Underground Press — Physical Prototype 001.

COWABUNGA!

# RPR-002 experiment result

Input `issues/issue_001/production/pages-5-10/_generated/issue_001_page_7_community_classifieds.png` (2112x3264); local edit: 240x60 px ink block in bare paper; profile `restrained_b2`.

| treatment | pixels changed (any difference) | % of page | pixels changed by more than 4/255 | % of page |
|---|---|---|---|---|
| production | 6,788,113 | 98.470% | 4,423,294 | 64.166% |
| isolated | 1,251,167 | 18.150% | 14,328 | 0.208% |

Mean absolute difference between the production and isolated treatments of the same unedited page: 7.95/255 (grain realisation differs; tone and layout are the same code path).

Interpretation: if `isolated` changes only a small area around the edit, grain is spatially stable and Page 8-9 style edits would no longer re-roll the whole sheet.
Not promoted: B2 and all comparison samples are unchanged and any switch needs HQ visual approval.

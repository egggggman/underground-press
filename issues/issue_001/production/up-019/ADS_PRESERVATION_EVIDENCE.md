# Advertisement preservation evidence (UP-019 sec.10)

- `design-system/ad-library/**` has **no diff** against HEAD (46 tracked files); no master was regenerated, recolored, redrawn or replaced.
- `python tools/verify_ads_integration.py` (Pages 5, 6, 7, 9, 10): **0 non-identical img placements**; every placement is byte-identical to its approved master (`ads_verification` report regenerated).
- Page 5 was re-laid out: its ad placements and the 470 x 300 pt art slot (AD-P05-01, y 262) are unchanged in size and position.
- Front Page candidate v002 (new placements, same helper `adb` and the same CSS as Pages 5-7): The Crust Bucket `design-system/ad-library/approved/crust-bucket.png` (sha256 `8610597f366d9a7c...`) and Tony's Donuts `.../tonys-donuts.png` (sha256 `8d09b0a506000df4...`), each referenced directly from the library, each 1536 x 1024 master shown whole (`object-fit: contain`, no crop) in a 200 x 150 pt frame at (14, 946) and (222, 946). The frame is 4:3 and the master 3:2, so the whole ad is shown with a small mat margin; no crop. `validate_page1_candidate.py` confirms both are approved-library references.
- No placement adjustment was made to any approved ad on Pages 5-7, 9, 10.

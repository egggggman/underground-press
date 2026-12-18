<!-- Verbatim HQ directive as pasted by Nick in the project chat, 2026-12-16T02:16:28Z (message cmsg_01VM9cdqC1f5SVR4SnntcZNUQb9wNqhyQbfCFGXzoSWtZH). "&amp;" in the title as it arrived is written here as "&". -->
# HQ — Defects 003 & 004 Methodology Acceptance

HQ accepts the reported Defect 003 correction and approves the revised Defect 004 validation methodology in principle.

The separation of untreated artwork isolation from deterministic whole-page press treatment is appropriate.

Before Windows execution, confirm that:

- Both Page 9 untreated images are mandatory.
- Both treated images and their exact reconstruction checks are mandatory.
- The Page 10 pixel comparison remains mandatory.
- Missing comparison inputs cannot produce an accepted Windows run.
- Original RED evidence remains preserved.
- Protected historical preview checksums remain unchanged.

The revised validator at `7917bde6b2189333dd52b8e75567f82c613035d5` contains missing-input skip logic. Demonstrate that the complete Windows execution gate fails closed through existing runner or integrity checks, or implement a narrowly scoped correction if necessary.

If existing safeguards satisfy these requirements, no additional implementation is authorized or necessary.

Return the controlling commit, verified package checksum and READY disposition.

No new artwork, editorial changes, threshold relaxation, redesign, merges or publication.

COWABUNGA!

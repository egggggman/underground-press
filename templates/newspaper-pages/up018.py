"""UP-018 editorial revision overlays (calendar, polls, Page 10). Originals stay in content/*/inventory.json."""
import json
from pathlib import Path

REV = Path(__file__).resolve().parents[2] / "issues/issue_001/production/up-018/revisions"


def _load(n):
    return json.loads((REV / n).read_text(encoding="utf-8"))


CAL = _load("calendar.up018.json")["entries"]
POLL = _load("polls.up018.json")
P10 = _load("page10.up018.json")

# ---- UP-019 versioned revisions layered over UP-018 (UP-018 files stay on disk as evidence) -------------------------
REV19 = Path(__file__).resolve().parents[2] / "issues/issue_001/production/up-019/revisions"


def _load19(n):
    return json.loads((REV19 / n).read_text(encoding="utf-8"))


_c19 = _load19("calendar.up019.json")
CAL = {**CAL, **_c19["entries"]}
INVITE = _c19["invitation_line"]
P10 = _load19("page10.up019.json")
ARTS = _load19("arts_feature.up019.json")
NOTICE = _load19("publication_notice.up019.json")["text"]
COPY_EDITS = _load19("copy_immersion.up019.json")["edits"]

# ---- HQ 2026-12-14 editorial authorizations (Decisions 15-21) layered over UP-019 (earlier files stay on disk) -------
REVHQ = Path(__file__).resolve().parents[2] / "issues/issue_001/production/hq-2026-12-14/revisions"


def _loadhq(n):
    return json.loads((REVHQ / n).read_text(encoding="utf-8"))


CAL_UP019, COPY_EDITS_UP019 = CAL, COPY_EDITS   # pre-HQ state, for validating the earlier masters and candidates
CAL = {**CAL, **_loadhq("calendar.hq20261214.json")["entries"]}
COPY_EDITS = {k: COPY_EDITS.get(k, []) + [e[:2] for e in _loadhq("copy_edits.hq20261214.json")["edits"].get(k, [])]
              for k in set(COPY_EDITS) | set(_loadhq("copy_edits.hq20261214.json")["edits"])}
_crhq = _loadhq("credits_classifieds.hq20261214.json")
CAPTION_CREDITS = {k: v["credit"] for k, v in _crhq["caption_credits"].items()}
CLS_OVERRIDES = {k: {f: v[f] for f in ("copy", "contact") if f in v} for k, v in _crhq["classified_overrides"].items()}

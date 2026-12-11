"""UP-018 editorial revision overlays (calendar, polls, Page 10). Originals stay in content/*/inventory.json."""
import json
from pathlib import Path

REV = Path(__file__).resolve().parents[2] / "issues/issue_001/production/up-018/revisions"


def _load(n):
    return json.loads((REV / n).read_text(encoding="utf-8"))


CAL = _load("calendar.up018.json")["entries"]
POLL = _load("polls.up018.json")
P10 = _load("page10.up018.json")

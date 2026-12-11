"""Refresh index.html's embedded dataset so the static page also works offline."""
from pathlib import Path
import json
import re

directory = Path(__file__).resolve().parent
data = json.loads((directory / "boss-data.json").read_text(encoding="utf-8"))
embed = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
index = directory / "index.html"
updated, n = re.subn(r'(<script type="application/json" id="wiki-data">).*?(</script>)',
                     lambda match: match.group(1) + embed + match.group(2),
                     index.read_text(encoding="utf-8"), flags=re.S)
if n != 1:
    raise SystemExit("Expected one embedded dataset; no files updated.")
index.write_text(updated, encoding="utf-8")

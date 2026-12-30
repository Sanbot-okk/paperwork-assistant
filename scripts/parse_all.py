from pathlib import Path
import xml.etree.ElementTree as ET

from paperwork_assistant.ingest import is_health_coverage, parse_sheet

DATA = Path("data/vosdroits-latest")

health = []
for path in sorted(DATA.glob("F*.xml")):
    root = ET.parse(path).getroot()
    if is_health_coverage(root):
        health.append(path)

print("health sheets:", len(health))

ok = 0
failed = []
for path in health:
    try:
        sheet = parse_sheet(path)
        if not sheet["text"]:
            failed.append((path.stem, "empty text"))
        else:
            ok += 1
    except Exception as e:
        failed.append((path.stem, f"{type(e).__name__}: {e}"))

print("parsed ok:", ok)
print("failed:", len(failed))
for sheet_id, reason in failed:
    print(" ", sheet_id, reason)
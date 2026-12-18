from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET

DC = {"dc": "http://purl.org/dc/elements/1.1/"}

def text_of(root, path, ns=None):
    el = root.find(path, ns)
    return "".join(el.itertext()).strip() if el is not None else None

SANTE_FOLDERS = {"Hospitalisation et soins à domicile"}

def is_health_coverage(root) -> bool:
    sub = text_of(root, "SousThemePere")
    folder = text_of(root, "DossierPere/Titre")
    return sub == "Sécurité sociale" or (sub == "Santé" and folder in SANTE_FOLDERS)

counts = Counter()
# for p in sorted(Path("data/vosdroits-latest").glob("F*.xml")):
#     root = ET.parse(p).getroot()
#     if text_of(root, "SousThemePere") == "Santé":
#         counts[text_of(root, "DossierPere/Titre")] += 1
# for key, n in counts.most_common():
#     print(n, key)

titles = []
for p in sorted(Path("data/vosdroits-latest").glob("F*.xml")):
    root = ET.parse(p).getroot()
    if is_health_coverage(root):
        # print(p, root.find("dc:title", DC))
        # break
        titles.append(text_of(root, "dc:title", DC))   # careful: dc: needs the namespace map
Path("data/health_titles.txt").write_text("\n".join(titles), encoding="utf-8")
print(len(titles))
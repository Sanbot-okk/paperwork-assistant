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

def flat(el):
    return "".join(el.itertext()).strip()


def collect(el, parts, skip=("TitreRiche",)):
    for child in el:
        if child.tag in skip:
            continue
        elif child.tag == "Cas":
            parts.append("Situation : " + flat(child.find("Titre")))
            collect(child, parts, skip=("Titre", "TitreRiche"))
        elif child.tag in ("Titre", "Paragraphe"):
            parts.append(flat(child))
        else:
            collect(child, parts, skip)


def parse_sheet(path) -> dict:
    root = ET.parse(path).getroot()
    parts = []
    for tag in ("Introduction", "Texte"):
        section = root.find(tag)
        if section is not None:
            collect(section, parts)
    return {
        "title": text_of(root, "dc:title", DC),
        "theme": root.find("Theme/Titre").text,
        "url": root.get("spUrl"),
        "date": root.find("dc:date", DC).text.split()[-1],
        "text": ("\n".join(parts)).replace("\xa0", " "),  # non-breaking space added in French typography before ?,!,;,:
    }

if __name__ == "__main__":
    result = parse_sheet("data/vosdroits-latest/F2958.xml")
    print(len(result["text"]))
    
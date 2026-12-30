from pathlib import Path
from paperwork_assistant.ingest import parse_sheet

FIXTURES = Path(__file__).parent / "fixtures"


def test_parse_carte_vitale():
    sheet = parse_sheet(FIXTURES / "F1069.xml")
    assert sheet["title"] == "Remboursement d'une consultation médicale"
    assert sheet["url"].startswith("https://www.")
    assert len(sheet["text"]) > 300

def test_cases_keep_their_label():
    sheet = parse_sheet(FIXTURES / "F265.xml")
    assert "Situation : Cas général" in sheet["text"]
    assert "Situation : Mineur âgé de 16 ans et plus" in sheet["text"]


def test_heading_appears_once():
    sheet = parse_sheet(FIXTURES / "F265.xml")
    assert sheet["text"].count("Qui peut avoir une carte Vitale") == 1
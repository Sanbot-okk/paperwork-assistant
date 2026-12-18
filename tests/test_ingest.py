from pathlib import Path
from paperwork_assistant.ingest import parse_sheet

FIXTURES = Path(__file__).parent / "fixtures"


def test_parse_carte_vitale():
    sheet = parse_sheet(FIXTURES / "F1069.xml")
    assert sheet["title"] == "Remboursement d'une consultation médicale"
    assert sheet["url"].startswith("https://www.")
    assert len(sheet["text"]) > 300
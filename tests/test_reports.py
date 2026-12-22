import pytest

from app import reports


def test_report_names_cannot_escape_the_report_directory(tmp_path, monkeypatch):
    monkeypatch.setattr(reports, "REPORT_DIR", str(tmp_path))
    (tmp_path / "april.csv").write_text("sku,name,quantity\n")
    assert reports.read_saved_report("april.csv").startswith("sku")
    with pytest.raises(ValueError):
        reports.read_saved_report("../../etc/passwd")

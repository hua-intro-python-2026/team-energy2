from app.storage import load_records


def test_load_converts_numbers(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("building,month,kwh\nB,2026-01,125.5\nB,2026-02,140.0\n", encoding="utf-8")
    assert load_records(data) == [{"building": "B", "month": "2026-01", "kwh": 125.5},
                                  {"building": "B", "month": "2026-02", "kwh": 140.0}]

def test_bad_row_is_skipped(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("building,month,kwh\nB,2026-01,125.5\nB,2026-02,abc\nC,2026-01,98.2\n", encoding="utf-8")
    assert load_records(data) == [{"building": "B", "month": "2026-01", "kwh": 125.5},
                                  {"building": "C", "month": "2026-01", "kwh": 98.2}]

def test_only_header_gives_empty_list(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("building,month,kwh\n", encoding="utf-8")
    assert load_records(data) == []

def test_missing_value_is_skipped(tmp_path):
    data = tmp_path / "records.csv"
    data.write_text("building,month,kwh\nB,2026-01\nC,2026-01,98.2\n", encoding="utf-8")
    assert load_records(data) == [{"building": "C", "month": "2026-01", "kwh": 98.2}]


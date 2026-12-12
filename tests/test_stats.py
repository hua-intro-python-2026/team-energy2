from app.stats import peak_month


def test_peak_month_normal_case():
    readings = [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "B", "month": "2026-02", "kwh": 140.0},
        {"building": "B", "month": "2026-03", "kwh": 130.0},
    ]

    assert peak_month(readings, "B") == "2026-02"


def test_peak_month_single_record():
    readings = [{"building": "B", "month": "2026-01", "kwh": 125.5}]

    assert peak_month(readings, "B") == "2026-01"


def test_peak_month_ignores_other_buildings():
    readings = [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "B", "month": "2026-02", "kwh": 140.0},
        {"building": "C", "month": "2026-03", "kwh": 200.0},
    ]

    assert peak_month(readings, "B") == "2026-02"


def test_peak_month_tie_returns_earlier_month():
    readings = [
        {"building": "B", "month": "2025-12", "kwh": 140.0},
        {"building": "B", "month": "2026-01", "kwh": 140.0},
    ]

    assert peak_month(readings, "B") == "2025-12"


def test_peak_month_tie_with_shuffled_records():
    readings = [
        {"building": "B", "month": "2026-02", "kwh": 140.0},
        {"building": "B", "month": "2026-01", "kwh": 140.0},
        {"building": "B", "month": "2026-03", "kwh": 120.0},
    ]

    assert peak_month(readings, "B") == "2026-01"


def test_peak_month_unsorted_input():
    readings = [
        {"building": "B", "month": "2026-03", "kwh": 130.0},
        {"building": "B", "month": "2026-01", "kwh": 140.0},
        {"building": "B", "month": "2026-02", "kwh": 125.5},
    ]

    assert peak_month(readings, "B") == "2026-01"


def test_peak_month_unknown_building():
    readings = [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "C", "month": "2026-01", "kwh": 98.2},
    ]

    assert peak_month(readings, "D") is None


def test_peak_month_empty_list():
    assert peak_month([], "B") is None

def test_peak_month_zero_consumption():
    readings = [
        {"building": "B", "month": "2026-01", "kwh": 0},
    ]

    assert peak_month(readings, "B") == "2026-01"
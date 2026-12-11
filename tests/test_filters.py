from app.filters import readings_for


def test_normal():
    SAMPLE = [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "B", "month": "2026-02", "kwh": 140.0},
        {"building": "C", "month": "2026-01", "kwh": 98.2},
    ]

    assert readings_for(SAMPLE, "B") == [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "B", "month": "2026-02", "kwh": 140.0},
    ]


def test_other():
    SAMPLE = [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "B", "month": "2026-02", "kwh": 140.0},
        {"building": "C", "month": "2026-01", "kwh": 98.2},
    ]

    assert readings_for(SAMPLE, "C") == [
        {"building": "C", "month": "2026-01", "kwh": 98.2},
    ]


def test_empty_readings_list():
    SAMPLE = []

    assert readings_for(SAMPLE, "B") == []


def test_building_not_found():
    SAMPLE = [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "C", "month": "2026-01", "kwh": 98.2},
    ]

    assert readings_for(SAMPLE, "Z") == []


def test_does_not_change_readings():
    SAMPLE = [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "B", "month": "2026-02", "kwh": 140.0},
        {"building": "C", "month": "2026-01", "kwh": 98.2},
    ]

    readings_for(SAMPLE, "B")

    assert SAMPLE == [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "B", "month": "2026-02", "kwh": 140.0},
        {"building": "C", "month": "2026-01", "kwh": 98.2},
    ]

def test_building_match_ignores_case_and_whitespace():
    SAMPLE = [
        {"building": "b", "month": "2026-01", "kwh": 125.5},
        {"building": " B ", "month": "2026-02", "kwh": 140.0},
        {"building": "C", "month": "2026-01", "kwh": 98.2},
    ]

    assert readings_for(SAMPLE, "B") == [
        {"building": "b", "month": "2026-01", "kwh": 125.5},
        {"building": " B ", "month": "2026-02", "kwh": 140.0},
    ]
from app.filters import readings_for
from app.records import SAMPLE

# Energy use
#SAMPLE = [
#     {"building": "B", "month": "2026-01", "kwh": 125.5},
#     {"building": "B", "month": "2026-02", "kwh": 140.0},
#     {"building": "C", "month": "2026-01", "kwh": 98.2},
# ]

def test_normal():
    assert readings_for(SAMPLE, "B") == [SAMPLE[0], SAMPLE[1]]

def test_other():
    assert readings_for(SAMPLE, "C") == [SAMPLE[2]]

def test_empty_readings_list():
    assert readings_for([], "B") == []

def test_building_not_found():
    assert readings_for(SAMPLE, "Z") == []

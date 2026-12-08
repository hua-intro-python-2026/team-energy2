from app.filters import readings_for
from app.records import SAMPLE


def test_normal():
    assert readings_for(SAMPLE, "B") == [SAMPLE[0], SAMPLE[1]]

def test_other():
    assert readings_for(SAMPLE, "C") == [SAMPLE[2]]

def test_empty_readings_list():
    assert readings_for([], "B") == []

def test_building_not_found():
    assert readings_for(SAMPLE, "Z") == []

from app.costs import energy_cost


def test_normal_reading():
    assert energy_cost(125.5, 0.20) == 25.1


def test_zero_reading():
    assert energy_cost(0, 0.20) == 0.0


def test_negative_reading():
    assert energy_cost(-10, 0.20) == -2.0

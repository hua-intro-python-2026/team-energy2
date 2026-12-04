import pytest

from app.costs import energy_cost


@pytest.mark.parametrize(
    ("kwh", "price_per_kwh", "expected"),
    [
        pytest.param(125.5, 0.20, 25.10, id="normal"),
        pytest.param(0, 0.25, 0.0, id="zero-consumption"),
        pytest.param(12.34, 0.27, 3.33, id="round-down"),
        pytest.param(12.37, 0.18, 2.23, id="round-up"),
        pytest.param(-10.25, 0.19, -1.95, id="negative-consumption"),
    ],
)
def test_energy_cost(kwh, price_per_kwh, expected):
    assert energy_cost(kwh, price_per_kwh) == expected

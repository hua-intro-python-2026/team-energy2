def energy_cost(kwh, price_per_kwh):
    """Return the cost of one reading in euro, rounded to 2 decimals.

    price_per_kwh is the price of one kWh in euro; the app passes 0.20.
    Negative consumption gives a negative cost at a positive price.

    >>> energy_cost(125.5, 0.20)
    25.1
    """
    return round(kwh * price_per_kwh, 2)

def peak_month(readings, building):
    """Return the month with the highest consumption for the given building.

    Choose the earliest month if consumption is tied. Return None if the
    building has no readings.
    Months must be in YYYY-MM format.
    """
    best_month = None
    best_kwh = None

    for reading in readings:
        if reading["building"] != building:
            continue

        month = reading["month"]
        kwh = reading["kwh"]

        if best_kwh is None or kwh > best_kwh:
            best_month = month
            best_kwh = kwh
        elif kwh == best_kwh and month < best_month:
            best_month = month

    return best_month

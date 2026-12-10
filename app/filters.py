def readings_for(readings, building):
    """Return the readings of one building, in the order they appear in `readings`.

    `readings` is a list of records: {"building": "B", "month": "2026-01", "kwh": 125.5}.
    The building matches after normalising: "b", " B " and "B" are the same building.
    Returns [] when the building has no readings.
    Does not change `readings`.
    """
    
    target = building.strip().upper()
    values = []

    for value in readings:
        if value["building"].strip().upper() == target:
            values.append(value)

    return values

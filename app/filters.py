def readings_for(readings, building):
    """Return copies of one building's readings in their original order.

    Building names are matched after trimming whitespace and ignoring case.
    Returns [] when the building has no readings.
    Does not modify `readings`.
    """
    target = building.strip().upper()
    values = []

    for value in readings:
        if value["building"].strip().upper() == target:
            values.append(value.copy())

    return values
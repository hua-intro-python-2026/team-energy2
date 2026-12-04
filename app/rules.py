def usage_level(kwh):
    """Return a label for one monthly reading: "low", "normal" or "high".

    Bands:
        kwh < 100          -> "low"
        100 <= kwh < 250   -> "normal"
        kwh >= 250         -> "high"

    >>> usage_level(150)
    'normal'
    """
    if kwh < 100:
        return "low"
    elif kwh < 250:
        return "normal"
    else:
        return "high"
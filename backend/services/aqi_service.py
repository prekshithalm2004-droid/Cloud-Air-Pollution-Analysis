def calculate_aqi_category(aqi):
    """
    Categorise AQI according to Indian CPCB AQI bands.
    """

    if aqi < 0:
        return "Invalid AQI"

    elif aqi <= 50:
        return "Good"

    elif aqi <= 100:
        return "Satisfactory"

    elif aqi <= 200:
        return "Moderate"

    elif aqi <= 300:
        return "Poor"

    elif aqi <= 400:
        return "Very Poor"

    else:
        return "Severe"


def calculate_aqi(pm25_sub_index):
    """
    Return the supplied PM2.5 sub-index and its category.

    This is a simplified category demonstration, not a
    complete CPCB AQI calculation.
    """

    category = calculate_aqi_category(pm25_sub_index)

    return {
        "aqi": round(float(pm25_sub_index), 2),
        "category": category
    }
    
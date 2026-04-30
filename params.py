def get_map_params(toponym):
    coordinates_str = toponym["Point"]["pos"]
    lon, lat = coordinates_str.split()
    try:
        bbox = toponym["boundedBy"]["Envelope"]
        lower_corner = bbox["lowerCorner"].split()
        upper_corner = bbox["upperCorner"].split()
        lower_lon, lower_lat = map(float, lower_corner)
        upper_lon, upper_lat = map(float, upper_corner)
        delta_lon = abs(upper_lon - lower_lon)
        delta_lat = abs(upper_lat - lower_lat)
        delta_lon *= 1.2
        delta_lat *= 1.2

    except (KeyError, TypeError):
        delta_lon = 0.005
        delta_lat = 0.005

    return {
        "ll": f"{lon},{lat}",
        "spn": f"{delta_lon},{delta_lat}"
    }
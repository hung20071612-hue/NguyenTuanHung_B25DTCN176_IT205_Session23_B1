from datetime import datetime, timedelta

DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

def predict_eta(departure_str: str, distance_km: float, speed: float = 60) -> datetime:

    departure_time = datetime.strptime(departure_str, DATETIME_FORMAT)

    hours_needed = distance_km / speed
    travel_duration = timedelta(hours=hours_needed)

    eta = departure_time + travel_duration
    return eta
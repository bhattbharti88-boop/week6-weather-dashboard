from datetime import datetime
from typing import Dict, List


# 🌬 Wind direction helper
def wind_direction(deg: int) -> str:
    directions = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    return directions[int((deg + 22.5) / 45) % 8]


# 🌤 Weather condition icons
WEATHER_ICONS = {
    "Clear": "☀️",
    "Clouds": "☁️",
    "Rain": "🌧️",
    "Drizzle": "🌦️",
    "Thunderstorm": "⛈️",
    "Snow": "❄️",
    "Mist": "🌫️",
    "Fog": "🌫️"
}


def get_weather_icon(condition: str) -> str:
    return WEATHER_ICONS.get(condition, "🌈")


# =========================
# CURRENT WEATHER PARSER
# =========================
def parse_current_weather(data: Dict) -> Dict:
    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "updated_at": datetime.fromtimestamp(data["dt"]).strftime("%Y-%m-%d %H:%M:%S"),
        "temperature": round(data["main"]["temp"]),
        "feels_like": round(data["main"]["feels_like"]),
        "condition": data["weather"][0]["description"].title(),
        "icon": get_weather_icon(data["weather"][0]["main"]),
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind_speed": round(data["wind"]["speed"] * 3.6),  # m/s → km/h
        "wind_dir": wind_direction(data["wind"].get("deg", 0)),
        "visibility": int(data.get("visibility", 0) / 1000),  # meters → km
        "sunrise": datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%H:%M"),
        "sunset": datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%H:%M"),
    }


# =========================
# 5-DAY FORECAST PARSER
# =========================
def parse_forecast(data: Dict) -> List[Dict]:
    daily_forecast = {}

    for entry in data["list"]:
        date = entry["dt_txt"].split(" ")[0]

        temp_min = entry["main"]["temp_min"]
        temp_max = entry["main"]["temp_max"]
        humidity = entry["main"]["humidity"]
        condition = entry["weather"][0]["main"]

        if date not in daily_forecast:
            daily_forecast[date] = {
                "date": datetime.strptime(date, "%Y-%m-%d").strftime("%a %d %b"),
                "temp_min": temp_min,
                "temp_max": temp_max,
                "humidity": humidity,
                "condition": condition,
                "icon": get_weather_icon(condition)
            }
        else:
            daily_forecast[date]["temp_min"] = min(
                daily_forecast[date]["temp_min"], temp_min
            )
            daily_forecast[date]["temp_max"] = max(
                daily_forecast[date]["temp_max"], temp_max
            )

    # Return only next 5 days
    return list(daily_forecast.values())[:5]

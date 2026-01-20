from weather_app.weather_api import WeatherAPI
from weather_app.weather_parser import parse_current_weather, parse_forecast
from weather_app.config import API_KEY


def main():
    print("\n🌤️  WEATHER DASHBOARD")
    print("=" * 25)

    if not API_KEY:
        print("❌ ERROR: API key not found.")
        print("👉 Please set OPENWEATHER_API_KEY in .env file")
        return

    api = WeatherAPI(API_KEY)

    while True:
        city = input("\nEnter city name (or 'quit'): ").strip()

        if city.lower() in ["quit", "exit"]:
            print("\n👋 Exiting Weather Dashboard. Goodbye!")
            break

        if not city:
            print("⚠️ Please enter a valid city name.")
            continue

        try:
            print("\n🔄 Fetching weather data...\n")

            current_data = api.get_current_weather(city)
            forecast_data = api.get_forecast(city)

            if not current_data or not forecast_data:
                print("❌ Failed to retrieve weather data.")
                continue

            current = parse_current_weather(current_data)
            forecast = parse_forecast(forecast_data)

            # ---- DISPLAY CURRENT WEATHER ----
            print(f"📍 Current Location: {current['city']}, {current['country']}")
            print(f"🕐 Last Updated: {current['updated_at']}\n")

            print("Current Weather:")
            print("────────────────")
            print(f"Temperature:   {current['temperature']}°C (Feels like: {current['feels_like']}°C)")
            print(f"Conditions:    {current['condition']} {current['icon']}")
            print(f"Humidity:      {current['humidity']}%")
            print(f"Wind:          {current['wind_speed']} km/h from {current['wind_dir']}")
            print(f"Pressure:      {current['pressure']} hPa")
            print(f"Visibility:    {current['visibility']} km")
            print(f"Sunrise:       {current['sunrise']}")
            print(f"Sunset:        {current['sunset']}")

            # ---- DISPLAY FORECAST ----
            print("\n5-Day Forecast:")
            print("───────────────")

            for day in forecast:
                print(
                    f"{day['date']}:  {day['icon']}  "
                    f"{round(day['temp_max'])}°C / {round(day['temp_min'])}°C  "
                    f"(Humidity: {day['humidity']}%)"
                )

        except Exception as e:
            print("❌ Unexpected error:", e)


if __name__ == "__main__":
    main()


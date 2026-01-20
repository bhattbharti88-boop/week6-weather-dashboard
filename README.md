# 🌤️ Weather Dashboard

A **Python-based command-line weather application** that provides **current weather** and a **5-day forecast** for any city worldwide using the **OpenWeatherMap API**. Designed for **ease of use, reliability, and performance**, featuring caching, temperature unit conversion, and favorite cities management.

---

## **Key Features**

- Retrieve **current weather**: temperature, feels like, humidity, wind, conditions, sunrise/sunset
- Display **5-day forecast** with daily summaries
- City search with optional country code
- **Temperature unit conversion**: Celsius ↔ Fahrenheit
- **Favorite cities** management
- Caching of API responses to reduce repeated API calls
- Robust **error handling** for invalid inputs and network issues
- Interactive and user-friendly **command-line interface**
- Color-coded and ASCII-enhanced weather display

---

## **Project Structure**
SAMPLE OUTPUT:
🌤️  WEATHER DASHBOARD
=========================

📍 Current Location: London, GB
🕐 Last Updated: 2026-01-20 15:00:00

Current Weather:
────────────────
Temperature:   8°C (Feels like: 5°C)
Conditions:    Light rain 🌧️
Humidity:      87%
Wind:          22 km/h from SW
Pressure:      1009 hPa
Visibility:    8 km
Sunrise:       07:45
Sunset:        16:30

5-Day Forecast:
───────────────
Thu 25 Jan:  🌧️   9°C / 6°C  (Humidity: 85%)
Fri 26 Jan:  ☁️   8°C / 4°C   (Humidity: 78%)
Sat 27 Jan:  ⛅   7°C / 3°C   (Humidity: 75%)
Sun 28 Jan:  ☀️   9°C / 4°C   (Humidity: 70%)
Mon 29 Jan:  ☀️  10°C / 5°C   (Humidity: 68%)


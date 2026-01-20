import unittest
from weather_app.weather_parser import parse_current_weather

class TestWeatherParser(unittest.TestCase):
    def test_parse_current_weather(self):
        sample_data = {
            "name": "London",
            "sys": {"country": "GB", "sunrise": 1600000000, "sunset": 1600040000},
            "main": {"temp": 10, "feels_like": 8, "humidity": 80, "pressure": 1012},
            "wind": {"speed": 5, "deg": 180},
            "weather": [{"main": "Rain", "description": "light rain"}]
        }
        result = parse_current_weather(sample_data)
        self.assertEqual(result["city"], "London")
        self.assertEqual(result["conditions"], "light rain")

if __name__ == "__main__":
    unittest.main()

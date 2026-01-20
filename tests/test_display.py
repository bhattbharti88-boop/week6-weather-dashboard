import unittest
from weather_app.weather_display import display_current_weather

class TestWeatherDisplay(unittest.TestCase):
    def test_display_format(self):
        sample_weather = {
            "city": "London",
            "country": "GB",
            "temperature": 10,
            "feels_like": 8,
            "humidity": 80,
            "wind": {"speed": 5, "deg": 180},
            "conditions": "light rain",
            "sunrise": "06:00",
            "sunset": "18:00"
        }
        output = display_current_weather(sample_weather)
        self.assertIn("London", output)
        self.assertIn("light rain", output)

if __name__ == "__main__":
    unittest.main()

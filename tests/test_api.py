import unittest
from weather_app.weather_api import WeatherAPI

class TestWeatherAPI(unittest.TestCase):
    def setUp(self):
        self.api = WeatherAPI(api_key="YOUR_API_KEY_HERE")

    def test_get_current_weather_invalid_city(self):
        result = self.api.get_current_weather("InvalidCityName")
        self.assertIsNone(result)

    def test_get_current_weather_valid_city(self):
        # Optional: skip real API call in initial testing
        pass

if __name__ == "__main__":
    unittest.main()

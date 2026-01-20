# weather_api.py

import requests
import json
import time
from pathlib import Path
from typing import Optional, Dict

# ✅ CLASS MUST START HERE (TOP-LEVEL, NO INDENT)
class WeatherAPI:
    """Handles all weather API interactions"""

    def __init__(self, api_key: str, base_url: str = "http://api.openweathermap.org/data/2.5"):
        self.api_key = api_key
        self.base_url = base_url
        self.cache_dir = Path("data/cache")
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.cache_duration = 600  # seconds

    def _get_cached_data(self, cache_key: str) -> Optional[Dict]:
        cache_file = self.cache_dir / f"{cache_key}.json"

        if cache_file.exists():
            if time.time() - cache_file.stat().st_mtime < self.cache_duration:
                with open(cache_file, "r") as f:
                    return json.load(f)
        return None

    def _save_to_cache(self, cache_key: str, data: Dict):
        cache_file = self.cache_dir / f"{cache_key}.json"
        with open(cache_file, "w") as f:
            json.dump(data, f, indent=2)

    def _make_request(self, endpoint: str, params: Dict):
        params["appid"] = self.api_key
        params["units"] = "metric"

        response = requests.get(
            f"{self.base_url}/{endpoint}",
            params=params,
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    def get_current_weather(self, city: str):
        cache_key = f"current_{city}"

        cached = self._get_cached_data(cache_key)
        if cached:
            return cached

        data = self._make_request("weather", {"q": city})
        self._save_to_cache(cache_key, data)
        return data

    def get_forecast(self, city: str):
        cache_key = f"forecast_{city}"

        cached = self._get_cached_data(cache_key)
        if cached:
            return cached

        data = self._make_request("forecast", {"q": city})
        self._save_to_cache(cache_key, data)
        return data

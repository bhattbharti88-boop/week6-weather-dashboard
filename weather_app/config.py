# config.py

import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# API configuration
API_KEY = os.getenv("OPENWEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5"
DEFAULT_UNIT = "metric"

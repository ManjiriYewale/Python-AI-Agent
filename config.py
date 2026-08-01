import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

BASE_URL = "https://openrouter.ai/api/v1"

# Automatically uses an available free model
MODEL_NAME = os.getenv("MODEL_NAME")
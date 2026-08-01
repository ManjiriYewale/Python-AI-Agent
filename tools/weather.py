import requests
from langchain_core.tools import tool


@tool
def weather_tool(city: str):
    """
    Get current weather for a city.
    """

    url = f"https://wttr.in/{city}?format=3"

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "Python-AI-Agent"
            }
        )

        if response.status_code != 200:
            return "❌ Unable to fetch weather."

        weather = response.text.strip()

        return f"""🌤 **Current Weather**

📍 {weather}
"""

    except requests.Timeout:
        return "⏳ Weather service timed out."

    except Exception:
        return "❌ Unable to fetch weather information."
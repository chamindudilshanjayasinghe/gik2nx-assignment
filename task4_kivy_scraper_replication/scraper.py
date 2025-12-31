import requests # type: ignore
from bs4 import BeautifulSoup # type: ignore
from datetime import datetime

HEADERS = {"User-Agent": "Mozilla/5.0 (GIK2NX Task 4)"}

def scrape_timeanddate(city: str):
    try:
        url = f"https://www.timeanddate.com/weather/sweden/{city}"
        r = requests.get(url, headers=HEADERS, timeout=10)

        if r.status_code != 200:
            raise ValueError(f"HTTP {r.status_code}")

        soup = BeautifulSoup(r.text, "html.parser")
        temp_tag = soup.find("div", class_="h2")
        cond_block = soup.find("div", id="qlook")

        if not temp_tag or not cond_block:
            raise ValueError("Weather data not found")

        return {
            "source": "TimeAndDate",
            "city": city,
            "temperature": temp_tag.get_text(strip=True),
            "condition": cond_block.find("p").get_text(strip=True),
            "timestamp": datetime.utcnow().isoformat()
        }

    except Exception as e:
        return {
            "source": "TimeAndDate",
            "city": city,
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }


def scrape_wunderground(city: str):
    try:
        url = f"https://www.wunderground.com/weather/se/{city}"
        r = requests.get(url, headers=HEADERS, timeout=10)

        if r.status_code != 200:
            raise ValueError(f"HTTP {r.status_code}")

        soup = BeautifulSoup(r.text, "html.parser")
        temp_tag = soup.find("span", class_="wu-value wu-value-to")
        cond_tag = soup.find("div", class_="condition-icon")

        if not temp_tag or not cond_tag:
            raise ValueError("Weather data not found")

        return {
            "source": "Wunderground",
            "city": city,
            "temperature": temp_tag.get_text(strip=True),
            "condition": cond_tag.get_text(strip=True),
            "timestamp": datetime.utcnow().isoformat()
        }

    except Exception as e:
        return {
            "source": "Wunderground",
            "city": city,
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }


def get_weather(city: str):
    result = scrape_timeanddate(city)
    if "error" in result:
        result = scrape_wunderground(city)
    return result

import requests
import urllib.parse
from bs4 import BeautifulSoup
import random
import time
import pandas as pd
from datetime import datetime

# Configure
TOKEN = "<your_token>"  # Set your Scrape.do token here
GEO_CODE = "us"
USE_SUPER = True  # residential proxies
REQUEST_TIMEOUT = 60
DELAY_BETWEEN_REQUESTS_SEC = 1.5  # be gentle
MAX_RETRIES_PER_NAME = 2

# Random name pools
FIRST_NAMES = [
    "John", "Jane", "Michael", "Sarah", "David", "Lisa", "Robert", "Emily", "James", "Jessica",
    "William", "Ashley", "Richard", "Amanda", "Joseph", "Jennifer", "Thomas", "Michelle",
    "Christopher", "Kimberly", "Charles", "Donna", "Daniel", "Carol", "Matthew", "Sandra",
    "Mark", "Nancy", "Paul", "Betty", "Steven", "Helen", "Andrew", "Sharon", "Joshua", "Cynthia",
    "Kevin", "Angela", "Brian", "Brenda", "George", "Emma", "Edward", "Olivia", "Ronald", "Sophia",
    "Timothy", "Ava", "Jason", "Isabella", "Jeffrey", "Mia", "Ryan", "Charlotte", "Jacob", "Amelia"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez",
    "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor",
    "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez",
    "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young", "Allen", "King", "Wright", "Scott"
]

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Connection': 'keep-alive',
}


def build_api_url(target_url: str) -> str:
    encoded_url = urllib.parse.quote(target_url, safe='')
    params = [
        ("token", TOKEN),
        ("url", encoded_url),
        ("geoCode", GEO_CODE),
    ]
    if USE_SUPER:
        params.append(("super", "true"))
    # Optionally: render/customHeaders if needed
    query = "&".join(f"{k}={v}" for k, v in params)
    return f"https://api.scrape.do/?{query}"


def parse_person(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")

    # Name + Age
    person_div = soup.find("div", id="personDetails")
    if person_div:
        first_name = person_div.get("data-fn", "")
        last_name = person_div.get("data-ln", "")
        name = f"{first_name} {last_name}".strip() or None
        age = person_div.get("data-age")
    else:
        name = None
        age = None

    # Address
    address = city = state = None
    addr_block = soup.find("a", {"data-link-to-more": "address"})
    if addr_block:
        street = addr_block.find("span", itemprop="streetAddress")
        city_el = addr_block.find("span", itemprop="addressLocality")
        state_el = addr_block.find("span", itemprop="addressRegion")
        address = street.text.strip() if street else None
        city = city_el.text.strip() if city_el else None
        state = state_el.text.strip() if state_el else None

    # Phone
    phone = None
    phone_block = soup.find("a", {"data-link-to-more": "phone"})
    if phone_block:
        tel = phone_block.find("span", itemprop="telephone")
        phone = tel.text.strip() if tel else None

    return {
        "name": name,
        "age": age,
        "address": address,
        "city": city,
        "state": state,
        "phone": phone,
    }


def try_scrape_name(first_name: str, last_name: str) -> dict:
    """Try a few URL patterns; return first successful parse (or empty)."""
    patterns = [
        f"https://www.truepeoplesearch.com/find/person/{first_name.lower()}-{last_name.lower()}",
        f"https://www.truepeoplesearch.com/find/person/{first_name.lower()}-{last_name.lower()}-new-york-ny",
        f"https://www.truepeoplesearch.com/results?name={urllib.parse.quote_plus(first_name + ' ' + last_name)}",
    ]

    last_error = None
    for url in patterns:
        for _ in range(MAX_RETRIES_PER_NAME):
            try:
                api_url = build_api_url(url)
                resp = requests.get(api_url, headers=HEADERS, timeout=REQUEST_TIMEOUT)
                if resp.status_code != 200:
                    last_error = f"HTTP {resp.status_code}"
                    time.sleep(0.8)
                    continue
                data = parse_person(resp.text)
                data.update({
                    "first_name": first_name,
                    "last_name": last_name,
                    "target_url": url,
                    "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                })
                return data
            except requests.RequestException as e:
                last_error = str(e)
                time.sleep(0.8)
                continue
    # Fallback empty
    return {
        "first_name": first_name,
        "last_name": last_name,
        "name": None,
        "age": None,
        "address": None,
        "city": None,
        "state": None,
        "phone": None,
        "target_url": None,
        "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "error": last_error,
    }


def main():
    if TOKEN == "<your_token>" or not TOKEN.strip():
        print("❌ Please set your Scrape.do token in bulk_scrape_1000.py (TOKEN).")
        return

    print("🚀 Bulk scrape of 1000 random names starting...")
    results = []

    # Generate 1000 random first/last pairs (with possible repeats)
    for i in range(1, 1001):
        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)
        print(f"[{i}/1000] {first} {last} ...", end=" ")
        data = try_scrape_name(first, last)
        # Be gentle
        time.sleep(DELAY_BETWEEN_REQUESTS_SEC)
        # Log status
        status = "OK" if data.get("name") else f"MISS ({data.get('error')})"
        print(status)
        results.append(data)

    # Save
    df = pd.DataFrame(results)
    df.to_excel("tps_bulk_1000.xlsx", index=False)
    df.to_csv("tps_bulk_1000.csv", index=False)
    print("✅ Done. Saved: tps_bulk_1000.xlsx and tps_bulk_1000.csv")


if __name__ == "__main__":
    main()

import requests
import urllib.parse
from bs4 import BeautifulSoup

# Your Scrape.do API token
TOKEN = "<your_token>"

# Target URL (example)
TARGET_URL = "https://www.truepeoplesearch.com/find/person/jane-doe"
encoded_url = urllib.parse.quote_plus(TARGET_URL)

# Scrape.do API endpoint - residential proxies + US geo
API_URL = f"https://api.scrape.do/?token={TOKEN}&url={encoded_url}&super=true&geoCode=us"

# Send request
response = requests.get(API_URL, timeout=60)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Extract Name + Age
person = soup.find("div", id="personDetails")
name = None
age = None
if person:
    fn = person.get("data-fn", "")
    ln = person.get("data-ln", "")
    name = f"{fn} {ln}".strip()
    age = person.get("data-age")

# Extract Address
address = city = state = None
addr_block = soup.find("a", {"data-link-to-more": "address"})
if addr_block:
    street_elem = addr_block.find("span", itemprop="streetAddress")
    city_elem = addr_block.find("span", itemprop="addressLocality")
    state_elem = addr_block.find("span", itemprop="addressRegion")
    address = street_elem.text.strip() if street_elem else None
    city = city_elem.text.strip() if city_elem else None
    state = state_elem.text.strip() if state_elem else None

# Extract Phone
phone = None
phone_block = soup.find("a", {"data-link-to-more": "phone"})
if phone_block:
    phone_elem = phone_block.find("span", itemprop="telephone")
    phone = phone_elem.text.strip() if phone_elem else None

print("Name:", name)
print("Age:", age)
print("Address:", address)
print("City:", city)
print("State:", state)
print("Phone:", phone)

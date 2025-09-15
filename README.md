# TruePeopleSearch Scraper via Scrape.do (Simple)

A minimal Python script that fetches a TruePeopleSearch person page through Scrape.do (residential proxies + US geo) and extracts:
- Name, Age
- Address, City, State
- Phone

> Note: Access to TruePeopleSearch may be restricted. You need a Scrape.do account and a valid API token. Use responsibly and follow all applicable laws and site terms.

## Setup

1) Create a virtual environment (recommended)
```bash
python -m venv .venv
. .venv/Scripts/Activate.ps1  # PowerShell on Windows
```

2) Install dependencies
```bash
pip install -r requirements.txt
```

3) Add your Scrape.do token
- Open `scraper.py` (for single scrape) or `bulk_scrape_1000.py` (for bulk)
- Replace `<your_token>` in `TOKEN = "<your_token>"`

4) Choose a mode:
- Single page scrape: update `TARGET_URL` in `scraper.py` with a real result page
- Bulk: just run the bulk script after setting token (it generates random names)

## Run (single)
```bash
python scraper.py
```

## Run (bulk - 1000 names)
```bash
python bulk_scrape_1000.py
```
- Saves `tps_bulk_1000.xlsx` and `tps_bulk_1000.csv`
- Adds basic delay between requests and minimal retry logic

Example single output:
```
Name: Jane Doe
Age: 35
Address: 123 Main St
City: New York
State: NY
Phone: (555) 123-4567
```

## Notes
- If you receive HTTP 4xx/5xx responses, check token validity, credits, and site restrictions.
- You can add `render=true` and `customHeaders=true` params to the API URL if needed.
- The bulk script may see misses for some names due to protection or no results; it records blanks and last error.

## License
MIT

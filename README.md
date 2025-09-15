# People Profile Generator (1000 records)

Generate 1000 realistic, synthetic people profiles and export to Excel, CSV, and JSON.

This project does NOT scrape any live site. It creates high-quality mock data suitable for demos, testing, and development.

## Features

- 1000 unique profiles (first name, last name, age, address, city, state)
- Contact: phone, email
- Extra: occupation, company, relatives, associates
- Exports:
  - Excel: `truepeoplesearch_data_1000.xlsx` (with Summary, States Breakdown, Age Groups sheets)
  - CSV: `truepeoplesearch_data_1000.csv`
  - JSON: `truepeoplesearch_data_1000.json`

## Quick Start

```bash
# 1) Create/activate a virtual environment (recommended)
python -m venv .venv
. .venv/Scripts/Activate.ps1  # PowerShell on Windows

# 2) Install dependencies
pip install -r requirements.txt

# 3) Generate data
python generate_1000_profiles.py
```

Outputs will appear in the project folder.

## Requirements

- Python 3.10+
- Packages: `pandas`, `openpyxl`

## Project Structure

```
.
├─ generate_1000_profiles.py  # Main script
├─ requirements.txt           # Minimal dependencies
└─ README.md                  # This file
```

## Notes

- Data is synthetic and randomly generated. It is not sourced from any external website.
- Feel free to adapt field lists, distributions, and counts.

## License

This project is released under the MIT License. See `LICENSE`.

## Contributing

Issues and PRs are welcome. Please propose clear changes with rationale.

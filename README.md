# Task 2: IP Geolocation & Logging

## Setup & Dependencies
1. Install `requests` from the repository root:
   ```bash
   pip install -r ../requirements.txt
   ```
2. Run the script:
   ```bash
   python ip_lookup.py
   ```
   This reads the 10 IPs from `ips.txt`, queries `https://ipinfo.io/<ip>/geo`, and writes `ip_locations.csv` and `ip_lookup.log`.

## Design Decisions
- Kept `ips.txt` as the single runtime source of IP addresses rather than duplicating the list in lookup logic (while keeping a helper to create `ips.txt` if missing).
- Added a 5-second timeout and `try/except` handling around `requests.get()` so timeouts, HTTP errors, non-200 status codes, invalid JSON, or missing `city` fields (such as reserved IP `252.78.152.40`) safely fall back to `'Unknown'` without aborting the run.
- Preserved the exact input order from `ips.txt` in `ip_locations.csv` and logged timestamp, IP, HTTP status code, and resolved city or error reason to `ip_lookup.log`.

## Effort Spent
- ~2.5 hours (API integration, exception handling, CSV/log formatting, and testing).

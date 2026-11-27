import csv
from datetime import datetime
from pathlib import Path
import requests

BASE_DIR = Path(__file__).resolve().parent
IPS_FILE = BASE_DIR / "ips.txt"
CSV_FILE = BASE_DIR / "ip_locations.csv"
LOG_FILE = BASE_DIR / "ip_lookup.log"

DEFAULT_IPS = [
    "121.127.64.72",
    "162.43.143.200",
    "77.214.254.242",
    "57.166.175.50",
    "62.111.224.144",
    "136.131.33.245",
    "52.245.54.118",
    "60.118.27.168",
    "86.57.64.142",
    "252.78.152.40",
]


def ensure_ips_file():
    if not IPS_FILE.exists():
        with open(IPS_FILE, "w", encoding="utf-8") as f:
            for ip in DEFAULT_IPS:
                f.write(f"{ip}\n")


def read_ips():
    with open(IPS_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def lookup_ip(ip):
    url = f"https://ipinfo.io/{ip}/geo"
    try:
        response = requests.get(url, timeout=5)
        status_code = response.status_code

        if status_code != 200:
            return "Unknown", str(status_code), f"Non-200 HTTP response ({status_code})"

        try:
            payload = response.json()
        except ValueError:
            return "Unknown", str(status_code), "Invalid JSON payload"

        city = payload.get("city")
        if not city or not isinstance(city, str) or not city.strip():
            return "Unknown", str(status_code), "Missing 'city' field in response"

        return city.strip(), str(status_code), city.strip()

    except requests.exceptions.Timeout:
        return "Unknown", "TIMEOUT", "Request timed out"
    except requests.exceptions.RequestException as exc:
        return "Unknown", "ERROR", f"Request error: {exc}"


def main():
    ensure_ips_file()
    ips = read_ips()

    results = []
    log_lines = []

    for ip in ips:
        city, status_code, detail = lookup_ip(ip)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        results.append((ip, city))
        log_lines.append(f"{timestamp} | {ip} | {status_code} | {detail}")

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ip", " city"])
        for ip, city in results:
            writer.writerow([ip, city])

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        for line in log_lines:
            f.write(line + "\n")

    print(f"Processed {len(results)} IPs. Saved {CSV_FILE.name} and {LOG_FILE.name}.")


if __name__ == "__main__":
    main()

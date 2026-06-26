import csv
import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("API_BASE_URL", "https://kipapp.bps.go.id/api/v1")
AUTH_TOKEN = os.getenv("AUTH_TOKEN")

URL = f"{BASE_URL}/skp/rk"

HEADERS = {
    "accept": "application/json, text/plain, */*",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7",
    "content-type": "application/x-www-form-urlencoded",
    "origin": "https://kipapp.bps.go.id",
    "referer": "https://kipapp.bps.go.id/",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36",
    "x-auth": f"Bearer {AUTH_TOKEN}",
}

with open("ubah-status-rk.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        payload = {
            "id": row["id"],
            "skpid": row["skpid"],
            "jenis": row["jenis"],
            "rencanakinerja": row["rencanakinerja"],
            "isselesai": row["isselesai"],
        }

        resp = requests.put(URL, data=payload, headers=HEADERS)
        print(f"[{row['id']}] {row['rencanakinerja'][:60]:60s} Status: {resp.status_code} - {resp.text}")

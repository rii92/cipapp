import csv
import json
import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("API_BASE_URL", "https://kipapp.bps.go.id/api/v1")
AUTH_TOKEN = os.getenv("AUTH_TOKEN")

URL = f"{BASE_URL}/skp/bulanan"

HEADERS = {
    "accept": "application/json, text/plain, */*",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7",
    "content-type": "application/json; charset=UTF-8",
    "origin": "https://kipapp.bps.go.id",
    "referer": "https://kipapp.bps.go.id/",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36",
    "x-auth": f"Bearer {AUTH_TOKEN}",
}

data_rows = []
common = {}

with open("input.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        common["id"] = row["id"]
        common["periodepenilaianid"] = int(row["periodepenilaianid"])
        common["flagmethod"] = int(row["flagmethod"])
        iki = [x.strip() for x in row["iki"].split(",") if x.strip()] if row["iki"] else []
        data_rows.append({
            "rk": row["rk"],
            "iki": iki,
            "flagrk": int(row["flagrk"]),
        })

payload = {
    **common,
    "data": data_rows,
}

resp = requests.post(URL, json=payload, headers=HEADERS)
print("Status Code:", resp.status_code)
print("Response:", resp.text)

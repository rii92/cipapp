import csv
import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("API_BASE_URL", "https://kipapp.bps.go.id/api/v1")
AUTH_TOKEN = os.getenv("AUTH_TOKEN")

URL = f"{BASE_URL}/kegiatan"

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

with open("input-kegiatan.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row.get("status", "TRUE") != "TRUE":
            print(f"[SKIP] {row['kegiatan'][:50]:50s} status=FALSE")
            continue

        payload = {
            "skpid": row["skpid"],
            "rkid": row["rkid"],
            "kegiatan": row["kegiatan"],
            "tanggal": row["tanggal"],
            "tanggalselesai": row["tanggalselesai"],
            "progres": int(row["progres"]) if row["progres"] else None,
            "jammulai": None,
            "jamselesai": None,
            "capaian": row["capaian"],
            "datadukung": row["datadukung"],
            "iscapaianskp": int(row["iscapaianskp"]) if row["iscapaianskp"] else None,
        }

        resp = requests.post(URL, json=payload, headers=HEADERS)
        print(f"[{row['kegiatan'][:50]:50s}] Status: {resp.status_code} - {resp.text}")

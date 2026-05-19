"""
Download reference screenshots for Blackjack game visual research.
Games: Balatro, Inscryption, Darkest Dungeon, Slay the Spire

HOW TO RUN:
  python3 Research/download_references.py

Requirements: Python 3.6+ (no extra packages needed — uses stdlib only)
Downloads to: Research/screenshots/
"""

import urllib.request
import urllib.error
import json
import os
import ssl
import time

# Fix for macOS Python SSL certificate issue
CTX = ssl.create_default_context()
try:
    import certifi
    CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    CTX.check_hostname = False
    CTX.verify_mode = ssl.CERT_NONE

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, "screenshots")

GAMES = [
    {"name": "balatro",          "app_id": 2379780,  "label": "Balatro"},
    {"name": "inscryption",      "app_id": 1092790,  "label": "Inscryption"},
    {"name": "darkest_dungeon",  "app_id": 262060,   "label": "Darkest Dungeon"},
    {"name": "slay_the_spire",   "app_id": 646570,   "label": "Slay the Spire"},
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15, context=CTX) as resp:
        return json.loads(resp.read().decode("utf-8"))

def download_image(url, dest_path):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20, context=CTX) as resp:
        with open(dest_path, "wb") as f:
            f.write(resp.read())

def get_screenshot_urls(app_id):
    api_url = f"https://store.steampowered.com/api/appdetails?appids={app_id}&filters=screenshots"
    data = fetch_json(api_url)
    app_data = data.get(str(app_id), {})
    if not app_data.get("success"):
        return []
    screenshots = app_data.get("data", {}).get("screenshots", [])
    # prefer full-size path_full, fall back to path_thumbnail
    urls = []
    for s in screenshots:
        url = s.get("path_full") or s.get("path_thumbnail")
        if url:
            urls.append(url)
    return urls

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Saving screenshots to: {OUTPUT_DIR}\n")

    for game in GAMES:
        name  = game["name"]
        label = game["label"]
        app_id = game["app_id"]

        game_dir = os.path.join(OUTPUT_DIR, name)
        os.makedirs(game_dir, exist_ok=True)

        print(f"── {label} (app {app_id})")

        try:
            urls = get_screenshot_urls(app_id)
        except Exception as e:
            print(f"   ✗ Could not fetch screenshot list: {e}")
            continue

        if not urls:
            print("   ✗ No screenshots found in API response")
            continue

        # Download first 6 screenshots per game (enough for reference)
        for i, url in enumerate(urls[:6], start=1):
            ext  = ".jpg" if ".jpg" in url.lower() else ".png"
            dest = os.path.join(game_dir, f"{name}_{i:02d}{ext}")

            if os.path.exists(dest):
                print(f"   {i}. already exists — skipping")
                continue

            try:
                download_image(url, dest)
                print(f"   {i}. saved → {os.path.basename(dest)}")
            except Exception as e:
                print(f"   {i}. ✗ {url[:60]}… — {e}")

            time.sleep(0.4)   # polite rate limit

        print()

    print("Done.")

if __name__ == "__main__":
    main()

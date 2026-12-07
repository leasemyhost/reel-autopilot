"""Ping IndexNow (Bing, Yandex, Seznam, Naver...) with the newest guide pages so they get crawled within hours.
Google doesn't use IndexNow; it reads sitemap.xml (submitted in Search Console)."""
import json, sys, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SITE, HOST, KEY = "https://guide.jayantkeguides.in", "guide.jayantkeguides.in", "fe3ed4ddc8cdf48b9d795b5dd3eb4089"
pages = sorted((ROOT / "docs/r").glob("*.html"), reverse=True)[:int(sys.argv[1]) if len(sys.argv) > 1 else 5]
urls = [f"{SITE}/", f"{SITE}/sitemap.xml"] + [f"{SITE}/r/{p.name}" for p in pages]
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"})
try:
    print("indexnow:", urllib.request.urlopen(req, timeout=30).status, len(urls), "urls")
except Exception as e:
    print("indexnow failed:", e)

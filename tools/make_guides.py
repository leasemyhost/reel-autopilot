"""Build the public guides site (GitHub Pages, /docs) from posted reels.
ManyChat auto-DM sends this link when someone comments the keyword. Newest reel first."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
CSS = """body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#0d0e13;color:#f2f0ec}
.wrap{max-width:680px;margin:0 auto;padding:24px 18px 60px}h1{font-size:26px;margin:8px 0 4px}
.sub{color:#a9a8b3;margin:0 0 22px}.card{background:#181a22;border:1px solid #262936;border-radius:16px;padding:18px;margin:14px 0}
.card h2{font-size:19px;margin:0 0 6px}.date{color:#8d8c97;font-size:13px}pre{white-space:pre-wrap;font:15px/1.6 inherit;margin:10px 0 0}
a{color:#f28a60}.btn{display:inline-block;margin-top:10px;background:#d9622b;color:#fff;padding:9px 14px;border-radius:10px;text-decoration:none;font-weight:600}
.top{background:linear-gradient(135deg,#2a1d47,#0d0e13);border-radius:18px;padding:18px;margin-bottom:8px}"""


def page(title, body):
    return (f'<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title><style>{CSS}</style></head><body><div class="wrap">{body}</div></body></html>')


def main():
    items = []
    for meta_p in sorted((ROOT / "posted").glob("*/meta.json"), reverse=True):
        d = meta_p.parent
        try:
            meta, spec = json.load(open(meta_p)), json.load(open(d / "spec.json"))
        except Exception:
            continue
        if not meta.get("permalink"):
            continue
        cap = spec.get("caption", "")
        cap = "\n".join(l for l in cap.splitlines() if not l.strip().startswith("#")).strip()
        items.append((d.name, spec.get("title") or d.name, cap, meta["permalink"]))
    OUT.mkdir(exist_ok=True)
    (OUT / "r").mkdir(exist_ok=True)
    cards = []
    for rid, title, cap, link in items[:60]:
        body = (f'<p><a href="../">← Saare guides</a></p><div class="card"><h2>{html.escape(title)}</h2>'
                f'<div class="date">{rid[:10]}</div><pre>{html.escape(cap)}</pre>'
                f'<a class="btn" href="{link}">Reel dekho</a></div>'
                '<p class="sub">Roz aisi AI tricks: Instagram <a href="https://www.instagram.com/jayantkeguidess/">@jayantkeguidess</a> follow karo.</p>')
        (OUT / "r" / f"{rid}.html").write_text(page(title, body), encoding="utf-8")
        cards.append(f'<div class="card"><div class="date">{rid[:10]}</div><h2><a href="r/{rid}.html">{html.escape(title)}</a></h2></div>')
    top = ('<div class="top"><h1>Jayant Ke Guides - AI Tricks</h1><p class="sub">Har reel ka poora step-by-step guide. '
           'Sabse naya upar.</p><a class="btn" href="https://www.instagram.com/jayantkeguidess/">Instagram pe follow karo</a></div>')
    (OUT / "index.html").write_text(page("Jayant Ke Guides - AI Tricks", top + "".join(cards)), encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    (OUT / "CNAME").write_text("guide.jayantkeguides.in\n")  # custom domain (Cloudflare CNAME -> leasemyhost.github.io)
    print("guides:", len(items))


if __name__ == "__main__":
    main()

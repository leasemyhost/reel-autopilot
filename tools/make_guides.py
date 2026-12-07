"""Build the public guides site (GitHub Pages /docs -> https://guide.jayantkeguides.in).
ManyChat auto-DM sends this link. Newest reel first. Each reel gets a page with its thumbnail,
step cards, a copyable prompt box and a follow CTA.

python3 tools/make_guides.py            # pages + missing thumbnails
python3 tools/make_guides.py --no-img   # pages only
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
IG = "https://www.instagram.com/jayantkeguidess/"
HANDLE = "@jayantkeguidess"
PILLARS = {
    "ai_banao": "AI se banao", "ai_kamai": "Kamai", "free_tools": "Free AI tools",
    "chatgpt_claude_tricks": "AI tricks", "tricks": "AI tricks", "news": "AI news", "ai_news": "AI news",
}

CSS = r"""
:root{--bg:#09090f;--card:#14141f;--line:#26263a;--txt:#f4f2ee;--mute:#9d9bab;--or:#ff7a3d;--pk:#ff3d7f;--vi:#7b5cff}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:'Poppins',system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--txt);background:var(--bg);
 background-image:radial-gradient(900px 500px at 85% -10%,rgba(255,122,61,.22),transparent 60%),
 radial-gradient(700px 500px at -10% 20%,rgba(123,92,255,.25),transparent 60%);background-attachment:fixed;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.wrap{max-width:760px;margin:0 auto;padding:22px 16px 120px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;letter-spacing:.2px}
.logo{width:38px;height:38px;border-radius:12px;display:grid;place-items:center;font-weight:800;
 background:linear-gradient(135deg,var(--or),var(--pk));box-shadow:0 6px 20px rgba(255,61,127,.35)}
.hero{margin:26px 0 18px}
.pill{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:600;padding:6px 12px;border-radius:999px;
 background:rgba(255,122,61,.12);color:#ffb08a;border:1px solid rgba(255,122,61,.3)}
h1{font-size:clamp(30px,7vw,44px);line-height:1.08;margin:14px 0 10px;font-weight:800;letter-spacing:-.5px}
.grad{background:linear-gradient(90deg,var(--or),var(--pk) 60%,#c56bff);-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{color:var(--mute);font-size:16px;line-height:1.6;margin:0 0 18px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;font-weight:700;font-size:15px;padding:13px 20px;border-radius:14px;
 background:linear-gradient(135deg,var(--or),var(--pk));color:#fff;box-shadow:0 10px 26px rgba(255,61,127,.32);border:0;cursor:pointer}
.btn.ghost{background:rgba(255,255,255,.06);box-shadow:none;border:1px solid var(--line)}
.stats{display:flex;gap:10px;margin:18px 0 6px;flex-wrap:wrap}
.stat{flex:1;min-width:96px;background:rgba(255,255,255,.04);border:1px solid var(--line);border-radius:16px;padding:12px 14px}
.stat b{display:block;font-size:22px}.stat span{color:var(--mute);font-size:12px}
.search{position:relative;margin:22px 0 12px}
.search input{width:100%;padding:15px 16px 15px 46px;border-radius:16px;border:1px solid var(--line);background:#11111a;color:var(--txt);font:inherit;font-size:15px;outline:none}
.search input:focus{border-color:var(--or)}
.search svg{position:absolute;left:16px;top:50%;transform:translateY(-50%);opacity:.6}
.chips{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px;margin-bottom:8px;scrollbar-width:none}
.chip{white-space:nowrap;font-size:13px;font-weight:600;padding:8px 14px;border-radius:999px;border:1px solid var(--line);background:#11111a;color:var(--mute);cursor:pointer}
.chip.on{color:#fff;border-color:transparent;background:linear-gradient(135deg,var(--or),var(--pk))}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
@media(min-width:640px){.grid{grid-template-columns:repeat(3,1fr)}}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;transition:transform .15s,border-color .15s}
.card:hover{transform:translateY(-3px);border-color:rgba(255,122,61,.5)}
.thumb{aspect-ratio:3/4;background:#1b1b2a center/cover no-repeat;position:relative}
.thumb .new{position:absolute;top:8px;left:8px;font-size:10px;font-weight:800;padding:4px 8px;border-radius:8px;background:var(--pk)}
.cbody{padding:10px 12px 12px}
.ctag{font-size:11px;color:#ffb08a;font-weight:600}
.ctitle{font-size:14px;font-weight:700;line-height:1.3;margin-top:4px}
.empty{color:var(--mute);text-align:center;padding:30px;display:none}
.bar{position:fixed;left:0;right:0;bottom:0;padding:12px 16px calc(12px + env(safe-area-inset-bottom));
 background:rgba(9,9,15,.86);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-top:1px solid var(--line);z-index:9}
.bar .in{max-width:760px;margin:0 auto;display:flex;align-items:center;gap:12px}
.bar .t{flex:1;font-size:13px;line-height:1.35}.bar .t b{display:block;font-size:14px}
.back{display:inline-flex;gap:6px;align-items:center;color:var(--mute);font-size:14px;margin:6px 0 14px}
.dhero{display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:center;margin-bottom:18px}
@media(min-width:560px){.dhero{grid-template-columns:170px 1fr}}
.dimg{width:100%;aspect-ratio:3/4;border-radius:16px;background:#1b1b2a center/cover no-repeat;border:1px solid var(--line)}
.dhero h1{font-size:clamp(22px,5.5vw,32px);margin:8px 0}
.meta{color:var(--mute);font-size:13px}
.sec{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px 16px;margin:12px 0}
.sec h3{margin:0 0 8px;font-size:15px;display:flex;gap:8px;align-items:center}
.sec p{margin:0;color:#dedbe6;line-height:1.7;font-size:15px}
.steps{list-style:none;margin:0;padding:0;counter-reset:s}
.steps li{counter-increment:s;position:relative;padding:12px 12px 12px 52px;margin:8px 0;background:#1a1a28;border:1px solid var(--line);border-radius:14px;line-height:1.55;font-size:15px}
.steps li:before{content:counter(s);position:absolute;left:12px;top:50%;transform:translateY(-50%);width:28px;height:28px;border-radius:9px;
 display:grid;place-items:center;font-weight:800;font-size:13px;background:linear-gradient(135deg,var(--or),var(--pk))}
.prompt{position:relative;background:#0f0f18;border:1px dashed rgba(255,122,61,.55);border-radius:16px;padding:16px 16px 56px;margin:12px 0;
 font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:14px;line-height:1.65;white-space:pre-wrap;color:#ffe2d3}
.prompt .lbl{display:block;font-family:'Poppins',sans-serif;font-size:12px;font-weight:700;color:#ffb08a;margin-bottom:8px;letter-spacing:.4px}
.copy{position:absolute;right:12px;bottom:12px;font:600 13px 'Poppins',sans-serif;padding:9px 14px;border-radius:10px;border:0;cursor:pointer;color:#fff;
 background:linear-gradient(135deg,var(--or),var(--pk))}
.warn{background:rgba(255,196,61,.08);border-color:rgba(255,196,61,.35)}
.warn h3{color:#ffd37a}
.more h3{margin-top:26px}
.foot{color:var(--mute);font-size:12px;text-align:center;margin-top:34px}

/* ---- motion & polish ---- */
.bg{position:fixed;inset:0;z-index:-1;overflow:hidden;pointer-events:none}
.bg i{position:absolute;border-radius:50%;filter:blur(70px);opacity:.45;animation:float 18s ease-in-out infinite alternate}
.bg i:nth-child(1){width:420px;height:420px;background:#ff7a3d;top:-120px;right:-120px}
.bg i:nth-child(2){width:380px;height:380px;background:#7b5cff;top:30%;left:-160px;animation-duration:22s}
.bg i:nth-child(3){width:300px;height:300px;background:#ff3d7f;bottom:-120px;right:10%;animation-duration:26s;opacity:.3}
@keyframes float{0%{transform:translate(0,0) scale(1)}50%{transform:translate(40px,60px) scale(1.15)}100%{transform:translate(-30px,20px) scale(.95)}}
.bg:after{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:40px 40px;mask-image:radial-gradient(ellipse at 50% 0,#000 30%,transparent 75%);-webkit-mask-image:radial-gradient(ellipse at 50% 0,#000 30%,transparent 75%)}
.grad{background-size:200% auto;animation:shine 5s linear infinite}
@keyframes shine{to{background-position:200% center}}
.logo{animation:pulse 3s ease-in-out infinite}
@keyframes pulse{50%{box-shadow:0 6px 30px rgba(255,61,127,.7);transform:rotate(-6deg) scale(1.05)}}
.btn{position:relative;overflow:hidden;transition:transform .2s,box-shadow .2s}
.btn:active{transform:scale(.96)}.btn:hover{transform:translateY(-2px);box-shadow:0 14px 34px rgba(255,61,127,.45)}
.btn:not(.ghost):after{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.45),transparent);transform:skewX(-20deg);animation:sweep 3.2s ease-in-out infinite}
@keyframes sweep{0%,55%{left:-60%}100%{left:130%}}
.pill .dot{width:7px;height:7px;border-radius:50%;background:#3dff8a;box-shadow:0 0 0 0 rgba(61,255,138,.7);animation:ping 1.6s infinite}
@keyframes ping{70%{box-shadow:0 0 0 8px rgba(61,255,138,0)}100%{box-shadow:0 0 0 0 rgba(61,255,138,0)}}
.ticker{overflow:hidden;margin:18px -16px 4px;border-block:1px solid var(--line);background:rgba(255,255,255,.025);mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent);-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent)}
.ticker div{display:flex;gap:26px;width:max-content;padding:10px 0;animation:marq 28s linear infinite;font-size:13px;font-weight:600;color:#cfcbe0}
.ticker span:before{content:"✦ ";color:var(--or)}
@keyframes marq{to{transform:translateX(-50%)}}
.stat{transition:transform .25s,border-color .25s}.stat:hover{transform:translateY(-3px);border-color:rgba(123,92,255,.6)}
.stat b{background:linear-gradient(90deg,#fff,#ffb08a);-webkit-background-clip:text;background-clip:text;color:transparent}
.card{position:relative;transition:transform .35s cubic-bezier(.2,.8,.2,1),border-color .3s,box-shadow .3s;transform-style:preserve-3d}
.card:hover{transform:translateY(-6px) scale(1.02);box-shadow:0 18px 40px rgba(0,0,0,.45),0 0 0 1px rgba(255,122,61,.35);border-color:transparent}
.thumb{overflow:hidden}.thumb:before{content:"";position:absolute;inset:0;background:inherit;background-size:cover;background-position:center;transition:transform .6s cubic-bezier(.2,.8,.2,1)}
.card:hover .thumb:before{transform:scale(1.08)}
.thumb:after{content:"";position:absolute;inset:auto 0 0 0;height:40%;background:linear-gradient(transparent,rgba(20,20,31,.9))}
.thumb .new{z-index:2;animation:bob 2s ease-in-out infinite}
@keyframes bob{50%{transform:translateY(-3px)}}
.chip{transition:all .25s}.chip:hover{color:#fff;border-color:rgba(255,122,61,.5)}
.chip.on{box-shadow:0 6px 18px rgba(255,61,127,.35)}
.search input{transition:border-color .25s,box-shadow .25s}.search input:focus{box-shadow:0 0 0 4px rgba(255,122,61,.15)}
.steps li{transition:transform .25s,border-color .25s}.steps li:hover{transform:translateX(4px);border-color:rgba(255,122,61,.45)}
.prompt{transition:box-shadow .3s}.prompt:hover{box-shadow:0 0 0 1px rgba(255,122,61,.5),0 12px 30px rgba(255,122,61,.12)}
.copy{transition:transform .2s}.copy:active{transform:scale(.94)}
.prog{position:fixed;top:0;left:0;height:3px;width:0;z-index:20;background:linear-gradient(90deg,var(--or),var(--pk),#c56bff);box-shadow:0 0 10px rgba(255,61,127,.7)}
.bar{animation:up .6s .8s both cubic-bezier(.2,.8,.2,1)}
@keyframes up{from{transform:translateY(110%)}}
.js .rv{opacity:0;transform:translateY(26px);transition:opacity .7s cubic-bezier(.2,.8,.2,1),transform .7s cubic-bezier(.2,.8,.2,1)}
.js .rv.in{opacity:1;transform:none}
.hero>*{animation:fadeup .8s both cubic-bezier(.2,.8,.2,1)}
.hero>*:nth-child(2){animation-delay:.1s}.hero>*:nth-child(3){animation-delay:.2s}.hero>*:nth-child(4){animation-delay:.3s}.hero>*:nth-child(5){animation-delay:.4s}.hero>*:nth-child(6){animation-delay:.5s}
.dhero{animation:fadeup .8s both cubic-bezier(.2,.8,.2,1)}
@keyframes fadeup{from{opacity:0;transform:translateY(22px)}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}.js .rv{opacity:1;transform:none}}
"""

FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap" rel="stylesheet">'
SEARCH_SVG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
IG_SVG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="#fff"/></svg>'


def bar():
    return (f'<div class="bar"><div class="in"><div class="t"><b>Roz ek FREE AI trick 🔥</b>Hindi mein, seedha kaam ki baat</div>'
            f'<a class="btn" href="{IG}">{IG_SVG} Follow</a></div></div>')


SITE = "https://guide.jayantkeguides.in"

MOTION_JS = """<script>document.documentElement.classList.add('js');
(function(){const els=[...document.querySelectorAll('.card,.sec,.prompt,.stat,.more h3,.lead')];els.forEach(e=>e.classList.add('rv'));
if(!('IntersectionObserver' in window)){els.forEach(e=>e.classList.add('in'));return}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const i=[...e.target.parentNode.children].indexOf(e.target)%6;
e.target.style.transitionDelay=(i*70)+'ms';e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.08,rootMargin:'0px 0px -30px 0px'});els.forEach(e=>io.observe(e));
const p=document.querySelector('.prog');if(p)addEventListener('scroll',()=>{const h=document.documentElement;p.style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+'%'},{passive:true});
if(matchMedia('(hover:hover)').matches)document.querySelectorAll('.card').forEach(c=>{c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
c.style.transform='translateY(-6px) perspective(700px) rotateY('+x*8+'deg) rotateX('+(-y*8)+'deg)'});c.addEventListener('mouseleave',()=>c.style.transform='')})})();</script>"""


def page(title, body, desc="Har reel ka step-by-step guide - FREE AI tricks, Hindi mein.", path="", image="", ld=None):
    url = f"{SITE}/{path}"
    extra = f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta property="og:type" content="article">'
    if image:
        extra += f'<meta property="og:image" content="{SITE}/{image}"><meta name="twitter:card" content="summary_large_image">'
    if ld:
        extra += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    return (f'<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><meta name="theme-color" content="#09090f">'
            f'<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">{extra}'
            f'{FONT}<style>{CSS}</style></head><body><div class="bg"><i></i><i></i><i></i></div>{"<div class=prog></div>" if path.startswith("r/") else ""}<div class="wrap">{body}<div class="foot">© Jayant Ke Guides · {HANDLE} · <a href="/about.html">About</a> · <a href="/privacy.html">Privacy</a> · <a href="/contact.html">Contact</a></div></div>{bar()}{MOTION_JS}</body></html>')


def parse_caption(cap):
    """caption -> intro, blocks [(kind, data)]: para | steps | prompt | warn"""
    lines = [l for l in cap.splitlines() if not l.strip().startswith("#")]
    paras = [p.strip() for p in "\n".join(lines).split("\n\n") if p.strip()]
    blocks, intro = [], ""
    for i, p in enumerate(paras):
        low = p.lower()
        if re.search(r"comment (mein|karo)|dm (mein|karo)|likho,? (sabko|main)|follow karo", low) and len(p) < 160:
            continue  # reel CTA - site has its own
        if i == 0:
            intro = p
            continue
        q = re.search(r'["“](.{25,}?)["”]', p, re.S)
        if q and ("prompt" in low or len(q.group(1)) > 60):
            before = p[:q.start()].strip().rstrip(":")
            if before:
                blocks.append(("para", before))
            blocks.append(("prompt", q.group(1).strip()))
            after = p[q.end():].strip()
            if after:
                blocks.append(("para", after))
            continue
        rows = p.splitlines()
        items = [re.sub(r"^\s*(\d+[.)]|[-•])\s*", "", r).strip() for r in rows if re.match(r"^\s*(\d+[.)]|[-•])\s+", r)]
        if len(items) >= 2:
            head = "\n".join(r for r in rows if not re.match(r"^\s*(\d+[.)]|[-•])\s+", r)).strip().rstrip(":")
            blocks.append(("steps", (head, items)))
            continue
        if low.startswith(("sach", "dhyan", "note", "zaroori", "warning")):
            blocks.append(("warn", p.split(":", 1)[1].strip() if ":" in p[:12] else p))
            continue
        blocks.append(("para", p))
    return intro, blocks


def render_blocks(blocks):
    out, n = [], 0
    for kind, data in blocks:
        if kind == "para":
            n += 1
            out.append(f'<div class="sec"><p>{html.escape(data).replace(chr(10), "<br>")}</p></div>')
        elif kind == "steps":
            head, items = data
            lis = "".join(f"<li>{html.escape(x)}</li>" for x in items)
            out.append(f'<div class="sec"><h3>✅ {html.escape(head or "Steps")}</h3><ol class="steps">{lis}</ol></div>')
        elif kind == "prompt":
            out.append(f'<div class="prompt"><span class="lbl">📋 PROMPT - copy karke paste karo</span><span class="ptxt">{html.escape(data)}</span>'
                       '<button class="copy" onclick="cp(this)">Copy prompt</button></div>')
        elif kind == "warn":
            out.append(f'<div class="sec warn"><h3>⚠️ Sach baat</h3><p>{html.escape(data)}</p></div>')
    return "".join(out)


COPY_JS = """<script>function cp(b){const t=b.parentNode.querySelector('.ptxt').innerText;
(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{b.textContent='Copied ✓'},()=>{
const r=document.createRange();r.selectNodeContents(b.parentNode.querySelector('.ptxt'));const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Select ho gaya - copy karo'});
setTimeout(()=>b.textContent='Copy prompt',2500)}</script>"""

LIST_JS = """<script>const q=document.getElementById('q'),cs=[...document.querySelectorAll('.chip')],cards=[...document.querySelectorAll('.card')];let cat='all';
function f(){const s=q.value.toLowerCase().trim();let n=0;cards.forEach(c=>{const ok=(cat==='all'||c.dataset.cat===cat)&&(!s||c.dataset.k.includes(s));c.style.display=ok?'':'none';n+=ok});
document.querySelector('.empty').style.display=n?'none':'block'}
q.addEventListener('input',f);cs.forEach(c=>c.onclick=()=>{cs.forEach(x=>x.classList.remove('on'));c.classList.add('on');cat=c.dataset.c;f()});</script>"""


def thumbnails(items):
    img = OUT / "img"
    img.mkdir(exist_ok=True)
    for it in items:
        dst = img / f"{it['id']}.jpg"
        if dst.exists():
            continue
        tmp = Path(f"/tmp/cover-{it['id']}.jpg")
        r = subprocess.run([sys.executable, str(ROOT / "tools/build_reel.py"), str(it["spec_path"]), f"/tmp/cv-{it['id']}",
                            "--cover-only", str(tmp)], capture_output=True, text=True)
        if r.returncode == 0 and tmp.exists():
            from PIL import Image
            im = Image.open(tmp).convert("RGB")
            im = im.crop((0, 120, 1080, 1560)).resize((540, 720))   # 3:4 like IG grid
            im.save(dst, quality=78, optimize=True)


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
        items.append({"id": d.name, "title": spec.get("title") or d.name, "caption": spec.get("caption", ""),
                      "link": meta["permalink"], "pillar": PILLARS.get(spec.get("pillar", ""), "AI tricks"),
                      "badge": spec.get("cover_badge", ""), "spec_path": d / "spec.json",
                      "seo_title": spec.get("seo_title") or spec.get("title") or d.name, "article": spec.get("article", ""),
                      "seo_desc": spec.get("seo_desc", "")})
    OUT.mkdir(exist_ok=True)
    (OUT / "r").mkdir(exist_ok=True)
    if "--no-img" not in sys.argv:
        try:
            thumbnails(items)
        except Exception as e:
            print("thumbnails skipped:", e)

    def img_url(it, pre=""):
        return f"{pre}img/{it['id']}.jpg" if (OUT / "img" / f"{it['id']}.jpg").exists() else ""

    cards = []
    for i, it in enumerate(items[:90]):
        intro, blocks = parse_caption(it["caption"])
        article = it.get("article") or ""
        more = "".join(
            f'<a class="card" href="{o["id"]}.html"><div class="thumb" style="background-image:url(\'{img_url(o, "../")}\')"></div>'
            f'<div class="cbody"><div class="ctag">{html.escape(o["pillar"])}</div><div class="ctitle">{html.escape(o["seo_title"])}</div></div></a>'
            for o in [x for x in items if x["id"] != it["id"]][:4])
        body = (f'<a class="back" href="../">← Saare guides</a>'
                f'<div class="dhero"><div class="dimg" style="background-image:url(\'{img_url(it, "../")}\')"></div><div>'
                f'<span class="pill">{html.escape(it["badge"] or it["pillar"])}</span><h1>{html.escape(it["seo_title"])}</h1>'
                f'<div class="meta">{it["id"][:10]} · {html.escape(it["pillar"])}</div></div></div>'
                + (f'<p class="lead">{html.escape(intro)}</p>' if intro else "")
                + render_blocks(blocks)
                + (f'<div class="sec"><h3>📖 Poori jaankari</h3><p>{html.escape(article).replace(chr(10), "<br>")}</p></div>' if article else "")
                + f'<div style="display:flex;gap:10px;flex-wrap:wrap;margin:18px 0"><a class="btn" href="{it["link"]}">▶ Reel dekho</a>'
                  f'<a class="btn ghost" href="{IG}">{IG_SVG} Aur tricks</a></div>'
                + f'<div class="more"><h3>Ye bhi dekho 👇</h3><div class="grid">{more}</div></div>' + COPY_JS)
        steps = [x for k, d in blocks if k == "steps" for x in d[1]]
        ld = {"@context": "https://schema.org", "@type": "HowTo", "name": it["seo_title"], "description": it["seo_desc"] or intro[:300],
              "inLanguage": "hi", "datePublished": it["id"][:10],
              "author": {"@type": "Person", "name": "Jayant Srivastava", "url": IG},
              "step": [{"@type": "HowToStep", "position": n + 1, "text": t} for n, t in enumerate(steps or [intro])]}
        if img_url(it):
            ld["image"] = f"{SITE}/{img_url(it)}"
        (OUT / "r" / f"{it['id']}.html").write_text(
            page(it["seo_title"], body, it["seo_desc"] or (intro or it["title"])[:155], f"r/{it['id']}.html", img_url(it), ld),
            encoding="utf-8")
        key = (it["title"] + " " + it["pillar"] + " " + intro).lower()
        cards.append(f'<a class="card" data-cat="{html.escape(it["pillar"])}" data-k="{html.escape(key)}" href="r/{it["id"]}.html">'
                     f'<div class="thumb" style="background-image:url(\'{img_url(it)}\')">{"<span class=new>NEW</span>" if i < 3 else ""}</div>'
                     f'<div class="cbody"><div class="ctag">{html.escape(it["pillar"])} · {it["id"][5:10]}</div>'
                     f'<div class="ctitle">{html.escape(it["seo_title"])}</div></div></a>')
    cats = sorted({it["pillar"] for it in items})
    chips = '<button class="chip on" data-c="all">Sab</button>' + "".join(
        f'<button class="chip" data-c="{html.escape(c)}">{html.escape(c)}</button>' for c in cats)
    TICK = "".join(f'<span>{html.escape(t)}</span>' for t in ['ChatGPT tricks','Gemini prompts','Free AI tools','Resume in 2 min','PPT banao AI se','Online kamai','Claude AI','AI news roz'])
    top = (f'<div class="brand"><div class="logo">J</div>Jayant Ke Guides</div>'
           f'<div class="hero"><span class="pill"><span class="dot"></span>Roz naya trick · 100% Hindi</span>'
           f'<h1>FREE AI tricks jo <span class="grad">time aur paisa</span> bachaye</h1>'
           f'<p class="lead">Har Instagram reel ka poora step-by-step guide - prompt copy karo, kaam ho gaya.</p>'
           f'<a class="btn" href="{IG}">{IG_SVG} Instagram pe follow karo</a>'
           f'<div class="stats"><div class="stat"><b>{len(items)}+</b><span>Guides</span></div>'
           f'<div class="stat"><b>₹0</b><span>Sab free tools</span></div><div class="stat"><b>Roz</b><span>Naya trick</span></div></div></div>'
           f'<div class="ticker"><div>{TICK}{TICK}</div></div>'
           f'<div class="search">{SEARCH_SVG}<input id="q" placeholder="Search karo: resume, PPT, website..."></div>'
           f'<div class="chips">{chips}</div><div class="grid">{"".join(cards)}</div>'
           f'<div class="empty">Kuch nahi mila 🤔 doosra word try karo</div>' + LIST_JS)
    (OUT / "index.html").write_text(page("Jayant Ke Guides - FREE AI Tricks Hindi mein", top,
        "Free AI tools aur ChatGPT/Gemini tricks ke step-by-step guide, simple Hindi mein - resume, PPT, website, kamai aur roz ki AI news."), encoding="utf-8")
    static = {
        "about": ("About - Jayant Ke Guides", "<h1>About</h1><p class='lead'>Jayant Ke Guides Jayant Srivastava (Varanasi) ka Hindi tech channel hai. "
                  "Yahan free AI tools, ChatGPT/Gemini/Claude tricks aur online kaam ke practical, step-by-step guide milte hain - jo Instagram reels mein dikhaye gaye hain. "
                  "Har guide ke facts official sources se check karke likhe jaate hain.</p>"),
        "privacy": ("Privacy Policy - Jayant Ke Guides", "<h1>Privacy Policy</h1><p class='lead'>Ye site koi account ya personal data nahi maangti. "
                    "Future mein Google AdSense ads dikhaye ja sakte hain; Google aur uske partners cookies se aapke visits ke hisaab se ads dikha sakte hain. "
                    "Aap <a href='https://adssettings.google.com'>Google Ads Settings</a> se personalised ads band kar sakte ho. Sawal ho to contact page dekho.</p>"),
        "contact": ("Contact - Jayant Ke Guides", f"<h1>Contact</h1><p class='lead'>Instagram DM: <a href='{IG}'>{HANDLE}</a><br>Website: <a href='https://jayantkeguides.in'>jayantkeguides.in</a></p>"),
    }
    for name, (t, b) in static.items():
        (OUT / f"{name}.html").write_text(page(t, '<a class="back" href="/">← Saare guides</a>' + b, t, f"{name}.html"), encoding="utf-8")
    urls = [f"{SITE}/"] + [f"{SITE}/r/{it['id']}.html" for it in items[:90]] + [f"{SITE}/{n}.html" for n in static]
    sm = "".join(f"<url><loc>{u}</loc>" + (f"<lastmod>{u.split('/r/')[1][:10]}</lastmod>" if "/r/" in u else "") + "</url>" for u in urls)
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + sm + "</urlset>")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    (OUT / ".nojekyll").write_text("")
    # hosting: Cloudflare Pages project "jkg-guides" (output dir docs/) -> guide.jayantkeguides.in
    print("guides:", len(items))


if __name__ == "__main__":
    main()

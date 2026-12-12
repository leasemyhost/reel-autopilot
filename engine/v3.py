"""Reel engine v3 - motion-graphics style (Jayant 13 Dec references).

Har line = ek scene: bada bold headline (kicker / BIG / sub), beech mein animated visual
(icon tile + focus brackets, checklist, prompt box typing, terminal, counter, NO-cross, end card),
neeche word-by-word caption with highlight pill. Cream paper <-> orange scenes, circle-wipe /
slide-blur transitions, floating bokeh, grain, light sweep, zoom punch, confetti, cursor clicks.

Spec format same as before (lines + sections with card types) - visuals are derived automatically.
Optional per-line override: lines[k]["v"] = {"type": "chat"|"terminal"|"check"|"icon"|"count"|"no", ...}
"""
import math
import random
import re
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "assets/fonts"
W, H, FPS = 1080, 1920, 30

PAPER = (246, 238, 222)
PAPER2 = (236, 224, 200)
ACC = (226, 78, 34)        # Jayant orange-red
ACC_D = (178, 52, 22)
INK = (28, 24, 22)
MUTE = (120, 108, 96)
WHITE = (255, 255, 255)
GREEN = (34, 170, 92)
TERM = (44, 26, 24)

HANDLE = "Jayant Ke Guides"
IG = "@jayantkeguidess"


# ------------------------------------------------------------------ helpers
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def prog(t, s, d):
    return clamp((t - s) / d) if d > 0 else float(t >= s)


def eo(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def eio(x):
    x = clamp(x)
    return 3 * x * x - 2 * x ** 3


def eback(x, s=1.9):
    x = clamp(x)
    return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2


def mix(a, b, q):
    return tuple(int(a[i] + (b[i] - a[i]) * q) for i in range(3))


@lru_cache(maxsize=128)
def disp(size):
    return ImageFont.truetype(str(FONTS / "ArchivoBlack.ttf"), size)


@lru_cache(maxsize=128)
def sans(size, weight="Bold"):
    f = ImageFont.truetype(str(FONTS / "DMSans.ttf"), size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


@lru_cache(maxsize=32)
def mono(size):
    return ImageFont.truetype(str(FONTS / "JetBrainsMono-Bold.ttf"), size)


_M = ImageDraw.Draw(Image.new("RGB", (1, 1)))


def tlen(s, f):
    return _M.textlength(s, font=f)


def paste(dst, sp, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0.01 or scale <= 0.02:
        return
    if abs(scale - 1) > 0.01:
        sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.BILINEAR)
    if abs(rot) > 0.3:
        sp = sp.rotate(rot, Image.BILINEAR, expand=True)
    if alpha < 0.99:
        sp = sp.copy()
        sp.putalpha(sp.split()[3].point(lambda v: int(v * alpha)))
    dst.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2))) if (
        0 <= int(cx - sp.width / 2) and 0 <= int(cy - sp.height / 2)
        and int(cx - sp.width / 2) + sp.width <= dst.width and int(cy - sp.height / 2) + sp.height <= dst.height) else _clip(dst, sp, int(cx - sp.width / 2), int(cy - sp.height / 2))


def _clip(dst, sp, x, y):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(dst.width, x + sp.width), min(dst.height, y + sp.height)
    if x1 <= x0 or y1 <= y0:
        return
    dst.alpha_composite(sp.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))


# ------------------------------------------------------------------ backgrounds (cached)
@lru_cache(maxsize=2)
def bg(red):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    if red:
        c0, c1 = np.array(ACC, np.float32), np.array(ACC_D, np.float32)
    else:
        c0, c1 = np.array(PAPER, np.float32), np.array(PAPER2, np.float32)
    r = np.sqrt(((xx - W * 0.5) / W) ** 2 + ((yy - H * 0.35) / H) ** 2)
    q = np.clip(r * 1.5, 0, 1)[..., None]
    a = c0 * (1 - q) + c1 * q
    rng = np.random.default_rng(7 if red else 3)
    a += rng.normal(0, 4.5, (H, W, 1))                      # paper grain
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB").convert("RGBA")


@lru_cache(maxsize=4)
def bokeh(r, red):
    s = r * 2 + 40
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    col = (255, 236, 220) if red else (255, 150, 90)
    ImageDraw.Draw(im).ellipse([20, 20, 20 + 2 * r, 20 + 2 * r], fill=col + (34 if red else 15,))
    return im.filter(ImageFilter.GaussianBlur(26))


BOKEH = [(random.Random(i).uniform(0, W), random.Random(i + 50).uniform(0, H), random.Random(i + 99).choice([40, 70, 110]),
          random.Random(i + 7).uniform(0.6, 1.4)) for i in range(9)]


def draw_bg(img, t, red):
    img.alpha_composite(bg(red))
    for x, y, r, sp in BOKEH:
        yy = (y - t * 38 * sp) % (H + 120) - 60
        xx = x + math.sin(t * 0.7 * sp + y) * 30
        paste(img, bokeh(r, red), xx, yy)


# ------------------------------------------------------------------ sprites
@lru_cache(maxsize=64)
def card(w, h, r=34, fill=WHITE, dark=False):
    pad = 50
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 22, pad + w, pad + h + 22], r, fill=(60, 30, 10, 70))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([pad, pad, pad + w, pad + h], r, fill=(TERM if dark else fill) + (255,))
    if not dark:
        d.rounded_rectangle([pad, pad, pad + w, pad + h], r, outline=(230, 220, 205, 255), width=2)
    return im


def window_bar(d, x, y, w, title, dark=False):
    for k, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([x + 26 + k * 30, y + 26, x + 44 + k * 30, y + 44], fill=c)
    d.text((x + 128, y + 35), title, font=sans(26, "Bold"), fill=(230, 210, 200) if dark else MUTE, anchor="lm")


@lru_cache(maxsize=64)
def icon_tile(sym, red):
    s = 250
    im = card(s, s, 56, fill=(255, 250, 242)).copy()
    d = ImageDraw.Draw(im)
    c = 50 + s / 2
    sym = sym or "J"
    if sym == "x":
        for a, b in [((-1, -1), (1, 1)), ((-1, 1), (1, -1))]:
            d.line([c + a[0] * 52, c + a[1] * 52, c + b[0] * 52, c + b[1] * 52], fill=ACC, width=20)
    elif sym == "ok":
        d.line([c - 60, c + 2, c - 16, c + 46, c + 64, c - 44], fill=GREEN, width=22, joint="curve")
    elif sym == "!":
        d.rounded_rectangle([c - 13, c - 72, c + 13, c + 22], 12, fill=ACC)
        d.ellipse([c - 15, c + 40, c + 15, c + 70], fill=ACC)
    elif sym == "clock":
        d.ellipse([c - 70, c - 70, c + 70, c + 70], outline=ACC, width=16)
        d.line([c, c, c, c - 42], fill=ACC, width=14)
        d.line([c, c, c + 34, c + 14], fill=ACC, width=14)
    else:
        f = disp(150 if len(sym) <= 1 else (110 if len(sym) <= 2 else 74))
        if sym == "₹":
            f = sans(160, "Black")
        d.text((c, c + 6), sym, font=f, fill=ACC, anchor="mm")
    return im


@lru_cache(maxsize=4)
def ig_icon(s=200):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    q = np.clip((xx + (s - yy)) / (2 * s), 0, 1)[..., None]
    c0, c1, c2 = np.array([254, 218, 117]), np.array([214, 41, 118]), np.array([79, 91, 213])
    arr = np.where(q < 0.5, c0 * (1 - q * 2) + c1 * q * 2, c1 * (2 - q * 2) + c2 * (q * 2 - 1))
    g = Image.fromarray(arr.astype(np.uint8), "RGB")
    m = Image.new("L", (s, s), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, s - 1, s - 1], int(s * 0.27), fill=255)
    im.paste(g, (0, 0), m)
    d = ImageDraw.Draw(im)
    w = max(6, s // 14)
    d.rounded_rectangle([s * .2, s * .2, s * .8, s * .8], int(s * .17), outline=WHITE, width=w)
    d.ellipse([s * .35, s * .35, s * .65, s * .65], outline=WHITE, width=w)
    d.ellipse([s * .66, s * .27, s * .73, s * .34], fill=WHITE)
    return im


def brackets(img, cx, cy, half, p, col):
    if p <= 0:
        return
    d = ImageDraw.Draw(img)
    hh = half * (1.35 - 0.35 * eback(p))
    L = 46
    a = int(255 * eo(p * 1.5))
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = cx + sx * hh, cy + sy * hh
            d.line([x, y, x - sx * L, y], fill=col + (a,), width=9)
            d.line([x, y, x, y - sy * L], fill=col + (a,), width=9)


def confetti(img, t, t0, cx=W / 2, cy=900, n=70, seed=3):
    u = t - t0
    if u < 0 or u > 2.2:
        return
    d = ImageDraw.Draw(img)
    rng = random.Random(seed)
    cols = [ACC, (255, 196, 61), GREEN, (79, 91, 213), (214, 41, 118)]
    for _ in range(n):
        ang = rng.uniform(-math.pi, 0)
        v = rng.uniform(500, 1300)
        x = cx + math.cos(ang) * v * u
        y = cy + math.sin(ang) * v * u + 900 * u * u
        r = rng.uniform(7, 14)
        rot = u * rng.uniform(4, 10)
        dx, dy = math.cos(rot) * r, math.sin(rot) * r * 0.5
        a = int(255 * clamp(1.6 - u))
        d.polygon([(x - dx, y - dy), (x + dy, y - dx), (x + dx, y + dy), (x - dy, y + dx)], fill=rng.choice(cols) + (a,))


@lru_cache(maxsize=2)
def cursor_sprite():
    im = Image.new("RGBA", (60, 80), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = [(6, 4), (6, 62), (20, 49), (31, 73), (41, 68), (30, 45), (50, 45)]
    d.polygon(pts, fill=INK, outline=WHITE)
    d.line(pts + [pts[0]], fill=WHITE, width=3)
    return im


# ------------------------------------------------------------------ text helpers
def fit(text, font_fn, size, maxw, minsize=40):
    while size > minsize and tlen(text, font_fn(size)) > maxw:
        size -= 4
    return font_fn(size)


def wrap(text, f, maxw):
    rows, cur = [], ""
    for w in text.split():
        cand = (cur + " " + w).strip()
        if cur and tlen(cand, f) > maxw:
            rows.append(cur)
            cur = w
        else:
            cur = cand
    if cur:
        rows.append(cur)
    return rows


def reveal_text(img, xy, text, f, fill, t, t0, dur=0.38, anchor="la", dy=60):
    """mask-reveal: text slides up from under a line + fades."""
    p = eo(prog(t, t0, dur))
    if p <= 0:
        return
    bbox = _M.textbbox((0, 0), text, font=f, anchor=anchor)
    w, h = bbox[2] - bbox[0] + 20, bbox[3] - bbox[1] + 30
    sp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sp).text((10 - bbox[0], 10 - bbox[1] + (1 - p) * dy), text, font=f, fill=fill + (255,))
    if p < 1:
        sp.putalpha(sp.split()[3].point(lambda v: int(v * clamp(p * 1.4))))
    _clip(img, sp, int(xy[0] + bbox[0] - 10), int(xy[1] + bbox[1] - 10))


def light_sweep(img, x0, y0, w, h, t, t0):
    p = prog(t, t0, 0.55)
    if p <= 0 or p >= 1:
        return
    band = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(band)
    cx = -120 + (w + 240) * eio(p)
    d.polygon([(cx - 40, 0), (cx + 50, 0), (cx - 10, h), (cx - 100, h)], fill=(255, 255, 255, 90))
    _clip(img, band.filter(ImageFilter.GaussianBlur(8)), x0, y0)


# ------------------------------------------------------------------ scene model
NEG = re.compile(r"\b(nahi|nahin|mat|na|no|galti|sach|warning|khatra|nakli|band|limit|pehle|mehenga|scam|fraud|dhoka|reject|fail)\b", re.I)
STEP = re.compile(r"step\s*\[?(\d+)\]?\s*:?", re.I)
G = {}


def split_cap(cap):
    toks = cap.split()
    kw = [i for i, w in enumerate(toks) if w.startswith("[") and w.endswith("]")]
    clean = [w.strip("[]") for w in toks]
    step = None
    m = STEP.search(cap)
    if m:
        step = int(m.group(1))
    if kw:
        a, b = kw[0], kw[-1]
        if b - a > 2:
            b = a
        kicker, big, sub = clean[:a], clean[a:b + 1], clean[b + 1:]
    else:
        n = min(2, len(clean))
        kicker, big, sub = [], clean[:n], clean[n:]
    if step is not None:
        kicker = [w for w in kicker if not re.fullmatch(r"step|\d+:?", w, re.I)]
        if big and re.fullmatch(r"\d+:?", big[0]):
            big = big[1:] or sub[:2]
            sub = sub[2:] if big == sub[:2] else sub
    big = " ".join(big).strip(":").upper() or " ".join(clean[:2]).upper()
    return " ".join(kicker).upper(), big, " ".join(sub).upper(), step, [w.strip(":,.") for w in clean], [w.strip("[]") for w in toks if w.startswith("[")]


def first_sym(word):
    if "₹" in word or re.search(r"paise|paisa|rupay|kamai|earn|salary", word, re.I):
        return "₹"
    m = re.search(r"\d+", word)
    if m and len(m.group()) <= 3:
        return m.group()
    w = re.sub(r"[^A-Za-z]", "", word)
    return (w[:1] or "J").upper()


def items_of(p):
    out = []
    for k in ("items", "lines", "checklist"):
        v = p.get(k)
        if isinstance(v, list):
            for x in v:
                out.append(x.get("title") or x.get("name") or x.get("text") if isinstance(x, dict) else str(x))
    if not out:
        for k in ("left", "right"):
            if isinstance(p.get(k), dict):
                out += [str(x) for x in p[k].get("lines", [])]
    return [re.sub(r"^\d+\s+", "", x).strip()[:30] for x in out if x][:5]


def plan(spec, B):
    lines = spec["lines"]
    scenes = []
    sec_of = {}
    for si, s in enumerate(spec["sections"]):
        for k in range(s["lines"][0], s["lines"][1] + 1):
            sec_of[k] = si
    prev_red = False
    for k, l in enumerate(lines):
        si = sec_of.get(k, 0)
        s = spec["sections"][si]
        p = s.get("params", {})
        kicker, big, sub, step, words, kws = split_cap(l["cap"])
        card = s["card"]
        a, b = s["lines"]
        pos = k - a
        last = k == len(lines) - 1
        red = bool(NEG.search(l["cap"])) and not last and k > 0
        if prev_red and red:
            red = False          # never two orange scenes back to back
        if k == 1 and not red and not NEG.search(lines[0]["cap"]):
            pass
        prev_red = red
        v = l.get("v")
        if not v:
            its = items_of(p)
            if k == 0:
                v = {"type": "icon", "sym": first_sym(kws[0] if kws else big)}
            elif last or card == "cta":
                v = {"type": "end"}
            elif red:
                v = {"type": "no", "sym": "clock" if re.search(r"\b(ghante|ghanton|der|time|minute|din)\b", l["cap"], re.I)
                     else "x" if re.search(r"\b(mat|nahi|nahin|na|no|nakli|galti|scam|fraud|dhoka|reject|fail)\b", l["cap"], re.I) else "!"}
            elif card == "terminal" and p.get("prompts"):
                pr = p["prompts"]
                v = {"type": "terminal", "title": p.get("window") or "terminal",
                     "rows": [re.sub(r"^[>›$\s]+", "", x.get("text", "") if isinstance(x, dict) else str(x)) for x in pr][: 1 + min(pos, 3)]}
            elif card == "chat" and p.get("messages"):
                m = p["messages"]
                v = {"type": "chat", "title": p.get("contact") or "Chat", "text": (m[min(pos, len(m) - 1)].get("text", "") if isinstance(m[min(pos, len(m) - 1)], dict) else str(m[min(pos, len(m) - 1)]))}
            elif card in ("stats", "big_number") and pos == 0:
                v = {"type": "count", "from": p.get("from", p.get("start_value", 0)), "to": p.get("to", p.get("end_value", 100)),
                     "label": p.get("label") or p.get("sub") or ""}
            elif re.search(r"likho|prompt|bolo|type|search", l["cap"], re.I) and step is not None or re.search(r"\bprompt\b", l["cap"], re.I):
                quote = re.findall(r"[‘'\"“](.+?)[’'\"”]", l.get("hi", "")) and None
                v = {"type": "chat", "title": p.get("window") or "AI chat", "text": sub.capitalize() or big.capitalize()}
            elif its and (card in ("steps", "hero", "list_scan", "crosses", "compare") or step is not None):
                n = len(its)
                upto = min(n, 1 + pos) if card != "hero" else n
                v = {"type": "check", "items": its, "upto": upto, "title": p.get("window") or p.get("checklist_title") or ""}
            else:
                v = {"type": "icon", "sym": first_sym(kws[0] if kws else big)}
        scenes.append({"k": k, "red": red, "kicker": kicker, "big": big, "sub": sub, "step": step, "words": words,
                       "kws": {w.strip(":,.").lower() for w in kws}, "v": v, "t0": B[k], "t1": B[k + 1]})
    return scenes


def setup(spec, B):
    global HANDLE, IG
    G["spec"], G["B"] = spec, B
    HANDLE = spec.get("handle", HANDLE)
    IG = spec.get("ig", IG)
    G["sc"] = plan(spec, B)


# ------------------------------------------------------------------ scene drawing
CY = 960


def draw_header(img, red):
    d = ImageDraw.Draw(img)
    ink = PAPER if red else INK
    d.ellipse([60, 60, 112, 112], fill=(INK if not red else PAPER))
    d.text((86, 87), "J", font=disp(30), fill=(PAPER if not red else ACC), anchor="mm")
    d.text((128, 72), HANDLE.upper(), font=disp(26), fill=ink, anchor="lt")
    d.text((128, 104), IG, font=sans(22, "Medium"), fill=mix(ink, PAPER if not red else ACC, 0.45), anchor="lt")
    paste(img, ig_icon(44), W - 90, 300, alpha=0.35)


def draw_headline(img, sc, tl, red):
    d = ImageDraw.Draw(img)
    x = 70
    y = 200
    ink = PAPER if red else INK
    acc = PAPER if red else ACC
    if sc["step"] is not None:
        txt = f"STEP {sc['step']:02d}"
        f = disp(24)
        w = tlen(txt, f) + 34
        a = eo(prog(tl, 0.0, 0.25))
        if a > 0:
            d.rounded_rectangle([x, y, x + w, y + 46], 23, fill=(INK if not red else PAPER) + (int(255 * a),))
            d.text((x + w / 2, y + 24), txt, font=f, fill=(PAPER if not red else ACC) + (int(255 * a),), anchor="mm")
        y += 62
    if sc["kicker"]:
        f = fit(sc["kicker"], disp, 34, 940, 22)
        reveal_text(img, (x, y), sc["kicker"], f, ink, tl, 0.02)
        y += 48
    fb = fit(sc["big"], disp, 150, 940, 70)
    rows = wrap(sc["big"], fb, 940)[:2] if tlen(sc["big"], fb) > 940 else [sc["big"]]
    for i, r in enumerate(rows):
        reveal_text(img, (x, y), r, fb, acc, tl, 0.08 + i * 0.07, dy=90)
        y += int(fb.size * 1.02)
    light_sweep(img, x - 10, y - int(fb.size * 1.02) * len(rows) - 10, 960, int(fb.size * 1.02) * len(rows) + 20, tl, 0.5)
    if sc["sub"]:
        fs = fit(sc["sub"], disp, 50, 940, 30)
        for i, r in enumerate(wrap(sc["sub"], fs, 940)[:2]):
            reveal_text(img, (x, y + 6), r, fs, ink, tl, 0.2 + i * 0.06)
            y += int(fs.size * 1.15)
    return y


def draw_watermark(img, sc, tl, red):
    word = (sc["big"].split() or ["J"])[0][:6]
    f = disp(420)
    sp = Image.new("RGBA", (int(tlen(word, f)) + 40, 520), (0, 0, 0, 0))
    col = (255, 255, 255, 30) if red else (226, 78, 34, 16)
    ImageDraw.Draw(sp).text((20, 0), word, font=f, fill=col)
    paste(img, sp, W / 2 - tl * 60 + 80, CY - 60)


def v_icon(img, v, tl, red, dur):
    s, _ = eback(prog(tl, 0.12, 0.45), 2.2), 0
    float_y = math.sin(tl * 2.2) * 8
    paste(img, icon_tile(v.get("sym", "J"), red), W / 2, CY + float_y, scale=0.4 + 0.6 * s, alpha=clamp(prog(tl, 0.12, 0.2)),
          rot=(1 - eo(prog(tl, 0.12, 0.5))) * 14)
    brackets(img, W / 2, CY + float_y, 200, prog(tl, 0.3, 0.45), PAPER if red else ACC)


def v_no(img, v, tl, red, dur):
    v_icon(img, {"sym": v.get("sym", "x")}, tl, red, dur)


def v_check(img, v, tl, red, dur):
    its, upto = v["items"], v["upto"]
    n = len(its)
    rh = 78
    w, h = 720, 60 + n * rh + (60 if v.get("title") else 0)
    sp = card(w, h, 30)
    p = eback(prog(tl, 0.08, 0.5), 1.4)
    base = Image.new("RGBA", sp.size, (0, 0, 0, 0))
    base.alpha_composite(sp)
    d = ImageDraw.Draw(base)
    y = 80
    if v.get("title"):
        d.text((90, y + 10), v["title"][:28], font=sans(30, "Bold"), fill=MUTE, anchor="lm")
        y += 60
    for i, it in enumerate(its):
        appear = 0.35 + max(0, i - (upto - 1)) * 99 if i >= upto else 0.25 + i * 0.22 if upto == n else (0.0 if i < upto - 1 else 0.35)
        if i >= upto:
            col = (200, 190, 178)
            d.rounded_rectangle([90, y + 14, 132, y + 56], 10, outline=col, width=4)
            d.text((156, y + 35), it, font=sans(40, "Bold"), fill=col, anchor="lm")
        else:
            a = eo(prog(tl, appear, 0.3))
            d.text((156 - (1 - a) * 30, y + 35), it, font=sans(40, "Bold"), fill=mix(WHITE, INK, a), anchor="lm")
            q = eback(prog(tl, appear + 0.1, 0.3))
            if q > 0:
                r = 21 * q
                d.ellipse([111 - r, y + 35 - r, 111 + r, y + 35 + r], fill=GREEN)
                if q > 0.6:
                    d.line([101, y + 36, 109, y + 44, 123, y + 27], fill=WHITE, width=6)
        y += rh
    paste(img, base, W / 2, CY, scale=0.85 + 0.15 * p, alpha=clamp(prog(tl, 0.08, 0.2)))


def v_chat(img, v, tl, red, dur):
    w, h = 800, 340
    base = card(w, h, 30).copy()
    d = ImageDraw.Draw(base)
    window_bar(d, 50, 50, w, v.get("title", "AI chat")[:22])
    bx0, by0, bx1, by1 = 50 + 40, 50 + 90, 50 + w - 40, 50 + h - 40
    d.rounded_rectangle([bx0, by0, bx1, by1], 22, outline=ACC, width=4, fill=(255, 252, 248))
    text = v.get("text", "")[:80]
    t_type0, cps = 0.45, max(14, len(text) / max(0.8, dur - 1.2))
    n = int(clamp((tl - t_type0) * cps, 0, len(text)))
    f = sans(36, "SemiBold")
    rows = wrap(text[:n], f, bx1 - bx0 - 120)[-3:]
    for i, r in enumerate(rows):
        d.text((bx0 + 26, by0 + 26 + i * 46), r, font=f, fill=INK)
    if n < len(text) or int(tl * 2.5) % 2 == 0:
        cx = bx0 + 26 + (tlen(rows[-1], f) if rows else 0) + 4
        cy = by0 + 26 + (len(rows) - 1 if rows else 0) * 46
        d.rectangle([cx, cy + 2, cx + 4, cy + 40], fill=ACC)
    sent = tl > t_type0 + len(text) / cps + 0.35
    d.rounded_rectangle([bx1 - 84, by1 - 76, bx1 - 20, by1 - 18], 16, fill=GREEN if sent else ACC)
    d.polygon([(bx1 - 66, by1 - 60), (bx1 - 36, by1 - 47), (bx1 - 66, by1 - 34)], fill=WHITE)
    p = eback(prog(tl, 0.08, 0.5), 1.4)
    paste(img, base, W / 2, CY, scale=0.85 + 0.15 * p, alpha=clamp(prog(tl, 0.08, 0.2)))
    # cursor glides to send button and clicks
    tc = t_type0 + len(text) / cps
    if tl > tc - 0.4:
        q = eio(prog(tl, tc - 0.4, 0.5))
        sx, sy = W / 2 + 330, CY + 240
        ex, ey = W / 2 + w / 2 - 70, CY + h / 2 - 60
        click = 0.85 if 0 < tl - (tc + 0.1) < 0.12 else 1.0
        paste(img, cursor_sprite(), sx + (ex - sx) * q + 20, sy + (ey - sy) * q + 30, scale=click)


def v_terminal(img, v, tl, red, dur):
    rows = v.get("rows") or ["ready"]
    w, h = 820, 110 + 64 * max(3, len(rows))
    base = card(w, h, 26, dark=True).copy()
    d = ImageDraw.Draw(base)
    window_bar(d, 50, 50, w, v.get("title", "terminal")[:24], dark=True)
    f = mono(32)
    y = 50 + 100
    t = tl - 0.4
    for i, r in enumerate(rows):
        r = r[:40]
        start = i * 0.9 if i < len(rows) - 1 else max(0, (len(rows) - 1) * 0.9)
        n = int(clamp((t - start) * 30, 0, len(r))) if i == len(rows) - 1 else len(r)
        d.text((50 + 36, y), "›", font=f, fill=(255, 140, 90))
        d.text((50 + 76, y), r[:n], font=f, fill=(250, 235, 225))
        if i == len(rows) - 1 and int(tl * 2.5) % 2 == 0:
            x = 50 + 76 + tlen(r[:n], f) + 4
            d.rectangle([x, y + 4, x + 16, y + 38], fill=(255, 140, 90))
        y += 64
    p = eback(prog(tl, 0.08, 0.5), 1.4)
    paste(img, base, W / 2, CY, scale=0.85 + 0.15 * p, alpha=clamp(prog(tl, 0.08, 0.2)))


def fmt(n):
    n = int(round(n))
    if n >= 100000:
        return f"{n / 100000:.1f}L".replace(".0L", "L")
    if n >= 1000:
        return f"{n:,}"
    return str(n)


def v_count(img, v, tl, red, dur):
    try:
        a, b = float(v.get("from", 0)), float(v.get("to", 100))
    except (TypeError, ValueError):
        a, b = 0, 100
    q = eo(prog(tl, 0.3, max(0.8, dur * 0.6)))
    val = a + (b - a) * q
    w, h = 720, 380
    base = card(w, h, 34).copy()
    d = ImageDraw.Draw(base)
    d.text((50 + w / 2, 50 + 170), fmt(val), font=disp(150), fill=ACC, anchor="mm")
    if v.get("label"):
        d.text((50 + w / 2, 50 + 300), str(v["label"])[:30], font=sans(36, "Bold"), fill=MUTE, anchor="mm")
    p = eback(prog(tl, 0.08, 0.5), 1.4)
    paste(img, base, W / 2, CY, scale=0.85 + 0.15 * p + (0.04 if q >= 1 and tl < 0.3 + dur * 0.6 + 0.15 else 0),
          alpha=clamp(prog(tl, 0.08, 0.2)))


def v_end(img, v, tl, red, dur):
    paste(img, ig_icon(230), W / 2, CY - 40, scale=0.4 + 0.6 * eback(prog(tl, 0.15, 0.5), 2.2), alpha=clamp(prog(tl, 0.15, 0.2)))
    brackets(img, W / 2, CY - 40, 190, prog(tl, 0.35, 0.45), ACC)
    d = ImageDraw.Draw(img)
    a = eo(prog(tl, 0.5, 0.3))
    if a > 0:
        d.text((W / 2, CY + 150), IG, font=disp(46), fill=INK + (int(255 * a),), anchor="mm")
    for i, (txt, col) in enumerate([("SAVE", INK), ("FOLLOW", ACC)]):
        q = eback(prog(tl, 0.7 + i * 0.15, 0.35))
        if q > 0:
            f = disp(36)
            w = tlen(txt, f) + 60
            cx = W / 2 + (-140 if i == 0 else 140)
            sp = Image.new("RGBA", (int(w) + 10, 80), (0, 0, 0, 0))
            ImageDraw.Draw(sp).rounded_rectangle([5, 5, w + 5, 75], 35, fill=col + (255,))
            ImageDraw.Draw(sp).text((w / 2 + 5, 41), txt, font=f, fill=WHITE, anchor="mm")
            paste(img, sp, cx, CY + 250, scale=q)
    confetti(img, tl, 0.6, W / 2, CY - 40, seed=9)


VIS = {"icon": v_icon, "no": v_no, "check": v_check, "chat": v_chat, "terminal": v_terminal, "count": v_count, "end": v_end}


def draw_caption(img, sc, tl, red):
    words = [w for w in sc["words"] if w]
    if not words:
        return
    dur = sc["t1"] - sc["t0"]
    chunks = [words[i:i + 3] for i in range(0, len(words), 3)]
    weights = [sum(len(w) + 2 for w in c) for c in chunks]
    tot = sum(weights)
    acc_t, ci = 0.0, 0
    span = dur * 0.92
    for i, wgt in enumerate(weights):
        if tl >= acc_t:
            ci = i
        acc_t += span * wgt / tot
    c0 = sum(span * w / tot for w in weights[:ci])
    cdur = span * weights[ci] / tot
    chunk = chunks[ci]
    f = disp(52)
    gap = 22
    ws = [tlen(w, f) for w in chunk]
    total = sum(ws) + gap * (len(chunk) - 1)
    x = W / 2 - total / 2
    y = 1500
    d = ImageDraw.Draw(img)
    local = tl - c0
    cur = min(len(chunk) - 1, int(local / max(0.01, cdur) * len(chunk)))
    ink = PAPER if red else INK
    for i, (w, tw) in enumerate(zip(chunk, ws)):
        a = eo(prog(local, i * 0.06, 0.18))
        if a <= 0:
            x += tw + gap
            continue
        hl = i == cur or w.lower() in sc["kws"]
        dy = (1 - a) * 24
        if hl:
            bg = (INK if red else ACC) if i == cur else (INK if not red else PAPER)
            fg = WHITE if not (red and i != cur) else ACC
            d.rounded_rectangle([x - 12, y - 40 + dy, x + tw + 12, y + 40 + dy], 12, fill=bg + (int(255 * a),))
            d.text((x, y + dy), w, font=f, fill=fg + (int(255 * a),), anchor="lm")
        else:
            d.text((x, y + dy), w, font=f, fill=ink + (int(255 * a),), anchor="lm")
        x += tw + gap


def draw_scene(img, sc, t, with_bg=True):
    tl = t - sc["t0"]
    red = sc["red"]
    if with_bg:
        draw_bg(img, t, red)
    if red:
        draw_watermark(img, sc, tl, red)
    if with_bg:
        draw_header(img, red)
    draw_headline(img, sc, tl, red)
    VIS[sc["v"]["type"]](img, sc["v"], tl, red, sc["t1"] - sc["t0"])
    draw_caption(img, sc, tl, red)
    if sc["k"] == len(G["sc"]) - 1:
        pass


# ------------------------------------------------------------------ frame + transitions
TR = 0.34


def scene_at(t):
    sc = G["sc"]
    k = 0
    for i, s in enumerate(sc):
        if t >= s["t0"]:
            k = i
    return k


def frame(t):
    sc = G["sc"]
    k = scene_at(t)
    cur = sc[k]
    img = Image.new("RGBA", (W, H))
    # incoming transition window: [t0, t0+TR]
    if k > 0 and t < cur["t0"] + TR:
        prev = sc[k - 1]
        p = eio(prog(t, cur["t0"], TR))
        if prev["red"] != cur["red"]:
            a = Image.new("RGBA", (W, H))
            draw_scene(a, prev, t)
            b = Image.new("RGBA", (W, H))
            draw_scene(b, cur, t)
            # circle wipe from the visual centre
            m = Image.new("L", (W, H), 0)
            r = 2300 * p
            ImageDraw.Draw(m).ellipse([W / 2 - r, CY - r, W / 2 + r, CY + r], fill=255)
            a.paste(b, (0, 0), m)
            if 0 < r < 2200:   # bright ring on the wipe edge
                ImageDraw.Draw(a).ellipse([W / 2 - r, CY - r, W / 2 + r, CY + r], outline=(255, 240, 225, 160), width=10)
            img = a
        else:
            # whip: old content slides up + blur, new rises from below (same bg underneath)
            a = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            draw_scene(a, prev, t, False)
            b = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            draw_scene(b, cur, t, False)
            img = Image.new("RGBA", (W, H))
            draw_bg(img, t, cur["red"])
            a2 = a.transform(a.size, Image.AFFINE, (1, 0, 0, 0, 1, int(H * 0.16 * p)), resample=Image.BILINEAR)
            a2 = a2.filter(ImageFilter.BoxBlur(int(10 * p)))
            a2.putalpha(a2.split()[3].point(lambda v: int(v * (1 - p))))
            b2 = b.transform(b.size, Image.AFFINE, (1, 0, 0, 0, 1, -int(H * 0.10 * (1 - p))), resample=Image.BILINEAR)
            if p < 0.95:
                b2 = b2.filter(ImageFilter.BoxBlur(int(8 * (1 - p))))
            b2.putalpha(b2.split()[3].point(lambda v: int(v * p)))
            img.alpha_composite(a2)
            img.alpha_composite(b2)
            draw_header(img, cur["red"])
    else:
        draw_scene(img, cur, t)
        # subtle zoom punch at scene start
        tl = t - cur["t0"]
        z = 1 + 0.025 * (1 - eo(prog(tl, TR, 0.5))) + 0.006 * math.sin(t * 1.3)
        if abs(z - 1) > 0.002:
            ww, hh = int(W / z), int(H / z)
            img = img.crop(((W - ww) // 2, (H - hh) // 2, (W - ww) // 2 + ww, (H - hh) // 2 + hh)).resize((W, H), Image.BILINEAR)
    return img.convert("RGB")


def events():
    """SFX events (time, name) for engine2.build_sfx_track."""
    ev = []
    for s in G["sc"]:
        t0, dur = s["t0"], s["t1"] - s["t0"]
        if s["k"] > 0:
            ev += [(t0 - 0.05, "whoosh"), (t0 + 0.12, "swoosh_in")]
        ev.append((t0 + 0.15, "pop"))
        v = s["v"]
        if v["type"] == "check":
            upto, n = v["upto"], len(v["items"])
            ts = [0.35 + i * 0.22 for i in range(n)] if upto == n else [0.45]
            ev += [(t0 + x, "ding") for x in ts[:upto]]
        elif v["type"] == "chat":
            text = v.get("text", "")[:80]
            cps = max(14, len(text) / max(0.8, dur - 1.2))
            ev += [(t0 + 0.45 + i / cps, "keys") for i in range(0, len(text), 2)]
            ev.append((t0 + 0.45 + len(text) / cps + 0.1, "click"))
        elif v["type"] == "terminal":
            ev += [(t0 + 0.4 + i * 0.05, "keys") for i in range(0, 24, 2)]
        elif v["type"] == "count":
            ev += [(t0 + 0.3 + i * 0.08, "tick") for i in range(int(max(0.8, dur * 0.6) / 0.08))]
            ev.append((t0 + 0.3 + max(0.8, dur * 0.6), "ding"))
        elif v["type"] == "end":
            ev += [(t0 + 0.6, "coin"), (t0 + 0.75, "ding")]
        elif v["type"] in ("icon", "no"):
            ev.append((t0 + 0.4, "click"))
    return ev

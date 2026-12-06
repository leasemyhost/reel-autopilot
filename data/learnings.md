# Learnings - @jayantkeguidess (baseline 22 Nov 2026)

Account: 18 followers, 9 reels, Digital creator. Profile niche abhi mixed (tech + family/food + travel).

| Reel | Topic | Views | Likes | Comments |
|---|---|---|---|---|
| Df15MtmMUU- | Claude ke free tokens claim karo (comment "Free") | **1,944** | 26 | 22 |
| Dfm1Fi2BafL | Guess the food challenge (family) | 523 | 18 | 1 |
| Df1D0Oxsm0w | Claude free tokens (same topic, pehla try) | 387 | 2 | 2 |
| Dfon-GVM99w | Food challenge with wife | 361 | 3 | 0 |
| Df3rvwRs0km | Free Hindi AI voiceover (TTSMaker) | 357 | 1 | 0 |
| Df9BWhps6TP | - | 349 | - | - |
| Df4elW8MhcR | Free Hindi AI voiceover (repost) | 310 | 2 | 0 |
| Df7OvH3sjQt | Claude skill: digital footprint remove | 294 | 3 | 0 |
| Dfm6dXoBJM9 | 60 shots skyshot | 267 | 4 | 0 |

## Kya chal raha hai
- **"FREE AI cheez + comment keyword"** sabse strong (5x baaki se). Free tools, free credits, free jugaad.
- Claude / AI tools topic par audience hai; baaki tech reels ~300 views baseline.
- Same topic dobara post karne se ek baar viral hua -> strong topics 7-10 din baad naye hook se repeat kar sakte hain.

## Kya nahi
- Personal/food/travel content tech audience ko confuse karta hai -> autopilot sirf AI/tech niche.
- Generic hashtags (#viralvideo #TRENDINGREELS) ka koi fayda nahi -> 3-5 specific (#claudeai #aitools #aihindi).

## Weekly review - 22 Nov 2026 (week 1 of autopilot)

**Data status: insights nahi mile.** `tools/insights.py` har reel ke `/insights` call par `400 (#10) Application does not have permission for this action` de raha hai. Account fields chal rahe hain (followers_count 18, media_count 12), sirf per-reel insights blocked. Fix: token mein `instagram_manage_insights` (aur Page ke liye `read_insights`) permission add karke token regenerate karo, phir `stats.yml` dobara chalao.

Autopilot ki pehli 3 reels (sab 22 Nov ko post hui, isliye abhi 24h bhi data nahi hota):

| Slot | Reel | Pillar | Hook formula | Length |
|---|---|---|---|---|
| morning | 5 free AI tools | free_tools | "X ke paise mat do" (dard + free) | 45.0s |
| noon | ChatGPT audio se notes | chatgpt_claude_tricks | "X karna band karo" (dard) | 37.8s |
| evening | Dukaan ki website, free AI | ai_kamai | result + time ("1 ghante mein") | 92.3s |

Followers: 18 -> 18 (baseline se koi change nahi). Top 3 / bottom 3 compare abhi possible nahi - sirf 3 reels, metrics zero.

### Double down (baseline data ke hisaab se, naya data aane tak)
- FREE AI tool + comment keyword wala format (baseline mein 1,944 views, 5x baaki se). Plan 23 Nov isi line par hai.
- Har reel 35-60s target; evening wali 92s lambi hai - avg watch time aane par check karna ki 60s+ reels drop to nahi ho rahi.

### Band / hold
- Koi pillar abhi flop declare nahi kiya (data nahi). PLAYBOOK pillars unchanged.
- Paid-only features (jaise ChatGPT audio upload) wale topics kam rakho jab tak data na bole - audience free chahti hai.

### Agle hafte ke 5 topic ideas (har fact post se pehle official source se verify karna)
1. free_tools: WhatsApp par Meta AI se free photo edit / sticker banana - exact prompt screen par.
2. chatgpt_claude_tricks: Gemini se Gmail ki lambi email thread 1 line mein summarize (free plan limit verify karo).
3. ai_kamai: Canva free + AI se local dukaan ke liye 7 din ke WhatsApp status posts ek baar mein (seedha kamai claim nahi, service idea + realistic rate).
4. free_tools: Google Lens se English notice/form ko Hindi mein samjho - bina typing (sarkari form, bill, dawai ka parcha nahi - medical advice nahi).
5. ai_news: "AI se UPI/KYC scam" - fake voice call pehchanne ke 3 signs (official RBI/NPCI advisory se hi facts).

## Weekly review - 29 Nov 2026 (week 2)

**Data source:** Graph API per-reel insights abhi bhi blocked (`(#10) Application does not have permission`, `instagram_manage_insights` missing). Isliye views = public play counts (vidIQ, 29 Nov ~19:00 IST). Reach, avg watch time, shares, saves **nahi mile**. 29 Nov wali reels sirf kuch ghante purani hain.

**Followers (@jayantkeguidess):** 18 -> **31 (+13)**. Sabse bada jump +8 on 28 Nov - Jayant ki khud ki 27 Nov wali reel ke baad.
**Gap:** 25-28 Nov koi autopilot reel post nahi hui (12 slot miss). Is hafte sirf 22-24 + 29 Nov = 12 reels.

| Reel | Pillar | Hook/cover | Len | Views main | Views 2nd |
|---|---|---|---|---|---|
| 27 Nov (Jayant manual) Google AI Studio se mobile pe website | ai_kamai | Devanagari caption, SEO keywords | 111s | **4,300** (124 likes) | - |
| 23 noon Free AI se naukri resume | chatgpt_claude_tricks | "Tumhara resume 10 minute mein, free AI se" | 86s | **1,100** | 148 |
| 22 eve Dukaan ki website, free AI | ai_kamai | "Dukaan ki website ... 1 ghante mein" | 92s | **903** | 144 |
| 29 noon Claude se apna desktop app | chatgpt_claude_tricks | "Tum bolo, Claude app bana dega. Free" | 76s | **757** (kuch ghante mein) | 128 |
| 24 eve ChatGPT Go ₹399 alert | ai_news | "Free ChatGPT Go khatam? ₹399 katne wale" | 85s | 189 | 189 |
| 23 mor Purani photo nayi | free_tools | "Studio ke paise mat do" | 71s | 131 | 130 |
| 23 eve Google AI Plus students | free_tools | "College mein ho? ₹4000 ka AI, free" | 75s | 124 | 123 |
| 24 noon ChatGPT bolke likho | chatgpt_claude_tricks | "Typing chhodo" | 83s | 123 | 186 |
| 29 mor Gemini PDF banao | free_tools | "Application 2 minute mein" | 72s | 123 (new) | 118 |
| 29 eve Notes se study website | free_tools | "Notes ab website banenge" | 82s | 113 (new) | 98 |
| 24 mor Gemini Tasks free | free_tools | "Kaam ab Gemini khud karega" | 93s | **90** | 46 |
| 28 Nov (manual) LMH Saarthi coaching app promo | - | - | 150s | 116 | - |

Autopilot total (main): ~3,650 views / 10 reels (22-mor, 22-noon purane page pe, count nahi). 2nd account (17.6K followers): ~1,300 / 10 reels.

### Top 3 vs bottom 3 (autopilot)
- **Top: resume (1.1K), dukaan website (903), Claude desktop app (757).** Teeno mein viewer ke haath mein ek **cheez banti hai** (resume / website / app) jo naukri ya kamai se judi hai. Hook "Tumhara X ... free AI se" / "X banao" - result pehle, tool baad mein.
- **Bottom: Gemini Tasks (90), dictation (123), AI Plus students (124)** (+ photo 131). Ye sab "feature X ab free / naya aaya" announcement hain - fayda abstract ya audience narrow (sirf students). Tool/feature ka naam hook ke center mein.
- Length: sab 70-93s, isse farak nahi dikha (Jayant ki 111s wali 4.3K gayi). 60-120s rule theek hai.
- Card types: sab reels mein lagbhag same set (hero/steps/terminal/chat/compare/crosses/cta) - card type se difference nahi. Top 2 mein 2nd card `list_scan` checklist ("Bas ye chahiye") tha - halka signal.
- Website topic 2 baar top mein (4.3K manual + 903) -> ye account ka strongest theme hai.
- Jayant ki 4.3K reel ka caption Devanagari Hindi + lambi SEO keyword line thi; hamare captions Roman Hinglish. Test karne layak.
- 2nd account ka audience (purana fashion/Diwali content) tech reels pe nahi chal raha; main account pe growth hai.

### Double down
1. **"AI se banao" format**: website, app, resume, bill/hisaab tool, document - viewer ke haath mein final cheez. Naukri / dukaan / kamai angle.
2. Hook: "Tumhara ___ , free AI se, ___ minute mein" - deliverable pehle, tool ka naam baad mein.
3. Website theme har hafte 1 baar, naye angle se (mobile se banao, live link, pehla client).
4. Caption test: 3 reels pe pehli line Devanagari keyword (jaise "AI से वेबसाइट बनाएं") + Roman body, compare karo.

### Band / kam karo
- **"Feature X ab free hai" announcement reels** (free_tools pillar 5/5 flop, 90-131 views). Free feature tabhi lo jab us se ek concrete cheez banti dikhe.
- Narrow audience offers (sirf students, sirf paid users) - kam.
- Abstract "agent/automation" topics (Gemini Tasks) - jab tak ek bahut concrete result na ho.

### Fix (Jayant ke liye)
- Insights permission: token mein `instagram_manage_insights` + Page `read_insights` add karke regenerate karo - bina iske watch time/shares/saves nahi milte.
- 25-28 Nov ke slots kyun miss hue, check karo (scheduled task / spec push).

### Agle hafte ke 5 topic ideas (post se pehle facts official source se verify)
1. ai_kamai: Website banayi, ab **pehla client** - AI se dukaan wale ko WhatsApp pitch message + free demo link (realistic rate math, guarantee nahi).
2. ai_banao: **Free AI se cover letter + naukri application email** (resume reel ka follow-up) - exact prompt screen par.
3. ai_banao: **Phone se dukaan ka bill/hisaab app** - Gemini Canvas (mobile) se, share link (Claude app reel ka phone version).
4. ai_banao: **Free AI mock interview** - Gemini Live / ChatGPT voice se HR interview practice (free limit verify).
5. ai_kamai: **Local dukaan ka menu/rate list website + QR code** free mein - customer scan kare, WhatsApp order.

## Weekly review - 6 Dec 2026 (week 3: 30 Nov - 6 Dec)

**Data source:** Graph API per-reel insights abhi bhi blocked (`(#10) Application does not have permission`, 33/33 reels). Views = public play counts (vidIQ, 6 Dec ~shaam IST). Reach, avg watch time, shares, saves **nahi mile**. 6 Dec wali reels kuch ghante purani hain.

**Followers (@jayantkeguidess):** 31 -> **39 (+8)**. Is hafte koi slot miss nahi hua (21/21), lekin 2 Dec evening (Google Maps) **do baar post hua** (Dgcgwq-SVK0 107s + Dgch1lqoXeN 97s) - duplicate check karna.
**Views main:** ~8,260 / 22 posts (pichhla hafta ~3,650 / 10). Avg ~375/reel - lagbhag same. **2nd account:** ~2,950 / 22 (sab 118-189, ek 14) - wahan tech audience abhi bhi nahi.

| Reel | Pillar | Hook / cover | Len | Main | 2nd |
|---|---|---|---|---|---|
| 30 eve QR menu dukaan ka | ai_kamai | "Tumhari dukaan ka QR menu, 10 minute" / Dukaan ka [QR] menu | 72s | **1,200** (36 likes) | 143 |
| 30 mor Naukri ka email | ai_kamai | "Naukri ka email, 2 minute mein, free" | 75s | **1,100** | 149 |
| 01 noon PPT free Gemini Canvas | tricks | "Tumhari PPT, 2 minute mein, free" | 83s | **1,100** | 138 |
| 04 eve WhatsApp SIM binding 1 Jan | tech_news | "Warning: 1 January se SIM bina WhatsApp band" | 100s | **1,100** | 140 |
| 02 mor Shaadi card | tricks | "Tumhara shaadi ka card, 5 minute" | 88s | **807** | 189 |
| 01 eve Pehla website client | ai_kamai | "Tumhara pehla client, 1 free demo se" | 103s | **722** (21 likes) | 150 |
| 30 noon Dukaan bill app | tricks | "Tumhari dukaan ka bill app" | 77s | 195 | 134 |
| 04 mor Dukaan WhatsApp auto-reply | ai_kamai | "Tumhari dukaan ka WhatsApp auto-reply" | 79s | 195 | 143 |
| 03 eve Dukaan video ad | ai_kamai | "Tumhari dukaan ka video ad" | 82s | 193 | 126 |
| 06 noon Dukaan logo | tricks | "Tumhari dukaan ka logo" | 93s | 190 (new) | 124 |
| 02 noon Naukri profile | ai_kamai | "Tumhara Naukri profile, 5 minute" | 102s | 153 | 139 |
| 02 eve Dukaan Google Maps (x2) | ai_kamai | "Tumhari dukaan Google Maps pe" | 107/97s | 133 + 136 | 138 + 127 |
| 01 mor Mock interview | ai_kamai | "Tumhara mock interview, phone pe" | 78s | 135 | 118 |
| 05 noon Udhaar hisaab | tricks | "Tumhara udhaar ka hisaab" | 85s | 132 | 14 |
| 03 noon Tuition pamphlet | ai_kamai | "Tuition ka pamphlet, 2 minute" | 70s | 132 | 144 |
| 05 eve WhatsApp catalog | ai_kamai | "Tumhari dukaan ka catalog" | 88s | 125 | 152 |
| 05 mor Shaadi biodata | ai_kamai | "Shaadi ka biodata? 5 minute" | 98s | 124 | 139 |
| 03 mor Excel formula | tricks | "Excel formula? Hindi mein bolo" | 97s | 123 | 131 |
| 06 mor Portfolio website | ai_kamai | "Tumhari naukri wali website" | 98s | 118 (new) | 128 |
| 04 noon Angrezi letter Hindi mein | tricks | "Tumhara angrezi letter, ab Hindi mein" | 109s | 116 | 155 |
| 06 eve Quotation PDF | ai_kamai | "Tumhara quotation, 2 minute" | 87s | 31 (kuch ghante) | 129 |

### Top 3 vs bottom 3
- **Top: QR menu (1.2K, 36 likes), Naukri email (1.1K), PPT (1.1K)** + SIM rule (1.1K). Sab mein ek concrete cheez banti hai (ya ek seedha khatra), aur audience **broad** hai: har job seeker, har student/office wala, har WhatsApp user. Shaadi card (807) bhi broad (har ghar mein shaadi).
- **Bottom: angrezi letter (116), portfolio website (118), Excel (123)** + biodata/catalog/tuition/udhaar (124-132). Ya to audience narrow (sirf dukaandaar, sirf Excel users, sirf portfolio wale) ya deliverable abstract ("samjho", "formula").
- **Dukaandaar-tools saturate ho gaye:** is hafte 9 reels dukaan owner ke liye (QR, bill, auto-reply, video ad, Maps x2, catalog, udhaar, logo, quotation). Sirf pehla (QR menu) chala, baaki 8 sab 125-195. Same hook template "Tumhari dukaan ka ___, N minute mein, free" baar-baar -> repetition. IG pe dukaandaar audience patli hai.
- **Hit rate gira:** 30 Nov-2 Dec mein 9 mein se 5 hit (700+), 3-6 Dec mein 12 mein se 1 (sirf news). 3 Dec wali reels 3 din baad bhi 123-193 -> breakout pehle 24-48h mein hota hai, baad mein nahi.
- **News kaam karti hai jab sabko lage:** SIM binding (deadline + "WhatsApp band") 1.1K - pichhle hafte ki ChatGPT Go news (189) narrow thi (sirf ChatGPT users).
- Length: hits 72-103s, flops 70-109s -> koi farak nahi. Card types: sab reels same set (hero/list_scan/chat/steps/compare/terminal/crosses/cta) -> card type se difference nahi dikha.
- 2nd account (17.6K): har reel ~120-190 flat, hit/flop ka farak nahi -> wahan algorithm tech reels ko push nahi kar raha.

### Double down
1. **Broad audience + final cheez**: naukri (email, resume), padhai/office (PPT, project), ghar ke kaam (shaadi/invite card). Hook mein deliverable pehle.
2. **"Sabke phone/paise" wali news** jismein deadline ya khatra ho (sirf official DoT/NPCI/RBI/company source se). Hafte mein 1-2.
3. Website-se-kamai series (pehla client 722, likes ratio achha) - part 2 (rate kaise bolein, client ko site deliver).
4. Strong topics 7-10 din baad naye hook se repeat (resume, PPT, shaadi card).

### Band / kam karo
- **Dukaandaar-only tools: max 2/hafta** (QR menu jaisa jo grahak bhi dekhe). Bill/catalog/auto-reply/logo/quotation type abhi band.
- Ek hi hook template lagataar nahi: "Tumhari dukaan ka ___" hata do, opening badalte raho (sawaal, warning, pehle-vs-baad number).
- Narrow skill topics (Excel formula, portfolio site, translate letter) kam.

### Fix (Jayant ke liye)
- Insights permission abhi bhi missing (3 hafte se): token mein `instagram_manage_insights` + Page `read_insights` add karke regenerate karo. Bina iske watch time/shares/saves nahi aate - sirf views pe decision ho raha hai.
- 2 Dec evening reel do baar post hui (97s + 107s versions) - post.yml ka "already posted" check dekho, ek delete kar sakte ho.

### Agle hafte ke 5 topic ideas (post se pehle facts official source se verify)
1. ai_news: **1 January se badalne wale phone/WhatsApp/UPI niyam** - sirf official notification wale (SIM binding reel ka follow-up), "kya karna hai" checklist.
2. ai_banao: **College project report / assignment PDF free Gemini se** (PPT reel ka follow-up) - sach bolo: khud padho, copy-paste mat jama karo.
3. ai_banao: **Fresher resume, 0 experience, free AI se** - resume (1.1K) + job email (1.1K) ka naya angle, naya hook.
4. ai_kamai: **Website client part 2** - demo ke baad rate kaise bolo + client ko live link kaise do (realistic math, guarantee nahi).
5. ai_banao: **Birthday/anniversary invite card + WhatsApp video invite** free Gemini se (shaadi card 807 ka follow-up, har ghar ka use).

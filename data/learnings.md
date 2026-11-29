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

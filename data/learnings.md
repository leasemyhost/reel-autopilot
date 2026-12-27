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

## Weekly review - 13 Dec 2026 (week 4: 7 - 13 Dec)

**Data status: is hafte views/reach/watch time/shares/saves - KUCH NAHI mila.**
- Graph API per-reel insights abhi bhi blocked (`(#10) Application does not have permission`, 50/50 reels) - 4 hafte se.
- Pichhle 2 review mein fallback vidIQ public play counts the; is baar vidIQ account ke **credits khatam** (har paid call "Not enough credits"). Isliye top 3 / bottom 3 ranking possible nahi. Koi pillar flop declare nahi kiya, PLAYBOOK pillars unchanged.

**Followers:** 39 (6 Dec, vidIQ) -> **41** (13 Dec, Graph API account field) = **+2** (pichhle hafte +8, usse pehle +13 - growth dheemi).
**Posts:** 17 reels (7-10 Dec 12/12, 11 Dec sirf morning, 13 Dec 3 + ek extra "weekly"). **5 slot miss: 11 Dec noon + evening, 12 Dec teeno** - na posted/ mein, na errors.log mein entry. Scheduled task / spec push check karna.

| Reel | Pillar | Hook | Len |
|---|---|---|---|
| 07 mor Fresher resume | ai_banao | "Fresher ho? Resume 5 minute mein, free" | 98s |
| 07 noon Papa ke number se fake call | tech_news | "Papa ke number se fake call? 3 settings abhi" | 92s |
| 07 eve Repo rate / EMI | tech_news | "Repo rate badha: ₹1,600 EMI ya ₹11 lakh byaaj?" | 96s |
| 08 mor Ghar ka budget sheet | ai_banao | "Paisa kahan gaya? Tumhara budget, 2 minute, free" | 96s |
| 08 noon English practice | tricks | "English atakti hai? Roz 10 minute, free AI" | 99s |
| 08 eve Bank ko EMI letter | tech_news | "Loan 27 mahine lamba? Bank ko ye letter bhejo" | 90s |
| 09 mor Bachat goal plan | ai_banao | "Bachat goal? Tumhara plan 2 minute mein, free" | 93s |
| 09 noon Viral video asli ya AI | tricks | "Tiger video asli hai? Free mein check karo" | 100s |
| 09 eve ₹500 tak SMS band | tech_news | "Warning: 1 January se ₹500 tak SMS band" | 91s |
| 10 mor Photo se anjaan log gayab | free_tools | "Photo mein anjaan log? Nano Banana 3 se gayab, free" | 101s |
| 10 noon WhatsApp Scam Alert | tech_news | "WhatsApp mein Scam Alert off hai? 1 minute mein on karo" | 99s |
| 10 eve Gemini + Claude dono free | tricks | "2026 ka top search: Gemini, Claude. Dono free" | 103s |
| 11 mor Photo background gayab | free_tools | "Stop! Background hatane ke paise mat do..." | 98s |
| 13 mor WhatsApp SIM rule badla | tech_news | "Warning: WhatsApp ka SIM rule badla, ye 3 kaam abhi karo" | 98s |
| 13 weekly 2027 calendar | tricks | "2027 ka calendar mat khareedo, free mein banao" | 85s |
| 13 noon Project report | ai_banao | "Project report: 3 ghante ka kaam, ab 5 minute, free" | 98s |
| 13 eve Aadhaar email free 31 Dec | tech_news | "Warning: tumhare Aadhaar ka ye kaam 31 Dec tak free" | 92s |

### Jo bina views ke dikh raha hai (structure check)
- **Pillar mix PLAYBOOK se hat gaya:** tech_news 7/17 (41%, target 20%), ai_banao 4/17 (24%, target 40%), tricks 4, free_tools 2. 6 Dec review ne sabse strong "AI se banao" bola tha, lekin is hafte news double ho gayi. Agle hafte wapas 40/25/20/15.
- **Dukaandaar-only: 0** - 6 Dec ka niyam follow hua.
- **Hook repetition naya:** "Warning: ..." 3 baar (9 eve, 13 mor, 13 eve) aur "___? ... 2 minute, free" 3 baar (budget, bachat, resume). Ek hi opening hafte mein max 2 baar.
- **Paisa/finance cluster** (repo rate, EMI letter, budget, bachat) - 4 reels ek hafte mein. Financial advice line ke paas hai; sirf "kaise check/likho" rakho, "kya karo" nahi.
- Length sab 85-103s (60-120s rule mein). Inline visuals (`v`: check/chat/terminal) sirf 2/17 reels mein - har reel mein 2-3 line pe visual daalo, warna scenes ek jaise lagte hain.
- 3 open series (13 Dec ke Part 2 - WhatsApp 2-step, viva sawaal, Aadhaar biometric lock) kal due hain: series se return viewer banta hai ya nahi, ye next review mein dekhna (agar data mile).

### Double down (pichhle data ke hisaab se, is hafte confirm nahi ho saka)
1. **AI se banao, broad audience** - naukri/padhai/ghar ki final cheez (resume, PPT, project report, card). Hafte mein 8-9.
2. **Sabke phone/paise wali news + deadline** - official source only, **max 3-4/hafta** (is hafte 7 ho gayi).
3. Series format (Part 2 kal) - continue, lekin har reel apne aap mein poori ho.

### Band / kam karo
- News pillar ko 20% pe wapas (shaam wali trending reel + max 1-2 aur).
- "Warning:" opening max 2/hafta. Paisa/EMI topics max 2/hafta.
- Dukaandaar-only (max 2) aur "feature X free" announcement - pichhla niyam jaari.

### Fix (Jayant ke liye) - IMPORTANT
- **Data ke bina review andha hai.** Do mein se ek karo: (a) Meta token mein `instagram_manage_insights` + Page `read_insights` add karke regenerate (best - reach/watch time/shares/saves sab milega), ya (b) vidIQ credits top-up (sirf public views).
- 11 Dec noon/evening + 12 Dec ke 3 slot kyun miss hue - scheduled task runs / Actions logs check karo.

### Agle hafte ke 5 topic ideas (post se pehle facts official source se verify)
1. ai_banao: **Naye saal 2027 ka greeting card + WhatsApp video wish, free Gemini se** - shaadi card (807) ka follow-up, har ghar ka use, 25-31 Dec trend.
2. tech_news: **1 January 2027 se kya-kya badal raha hai - ek checklist** (SIM binding, ₹500 SMS, Aadhaar free update deadline - sirf official notification wale) - hafte ki ek news reel mein sab, "kya karna hai" ke saath.
3. ai_kamai: **Website client part 2** - demo ke baad rate kaise bolo + client ko live link kaise do (6 Dec se pending; realistic math, guarantee nahi).
4. ai_banao: **Bachchon ka school project chart/model idea + printable PDF, free Gemini se** - parents + students dono broad audience (project report ka school version).
5. tricks: **Naye saal ka 30 din ka plan (naukri prep / padhai / fitness nahi) ek prompt se, Gemini/ChatGPT free** - resolution trend, deliverable = printable plan.

## Weekly review - 20 Dec 2026 (week 5: 14 - 20 Dec)

**Data status: lagaatar doosra hafta bina views ke.**
- Graph API per-reel insights abhi bhi blocked (`(#10) Application does not have permission`, 72/72 reels) - 5 hafte se.
- vidIQ fallback: balance **0 credits** (plan 150/mahina, reset 24 Dec). Isliye views/reach/watch time/shares/saves kuch nahi mila, top 3 / bottom 3 by performance possible nahi. Koi pillar flop declare nahi kiya - **PLAYBOOK pillars unchanged**.

**Followers:** 41 (13 Dec) -> **45** (20 Dec, Graph API account field) = **+4** (pichhle hafte +2, usse pehle +8, +13). Media count 82.
**Posts:** **21/21 slot + 1 extra weekly = 22 reels**, koi miss nahi, errors.log khaali. 11-12 Dec wala gap is hafte repeat nahi hua.

| Reel | Pillar | Hook | Len | Inline `v` |
|---|---|---|---|---|
| 14 mor WhatsApp 6 ank taala | tricks | "Stop! WhatsApp pe 6 ank ka taala abhi lagao" | 89s | 7 |
| 14 noon Viva 10 sawaal (Part 2) | ai_banao | "Tumhara viva: 10 sawaal pehle hi, free AI se" | 70s | 0 |
| 14 eve Aadhaar angootha clone | tech_news | "Stop! Tumhara Aadhaar angootha clone ho sakta hai" | 88s | 0 |
| 15 mor Video se notes | tricks | "1 ghante ka video, 2 minute mein notes" | 71s | 8 |
| 15 noon 2026 Recap share se pehle | ai_banao | "Stop! 2026 Recap share karne se pehle ye dekho" | 76s | 6 |
| 15 eve UPI fail ₹100 roz | tech_news | "UPI fail, paise kate? Late hua to ₹100 roz" | 81s | 3 |
| 16 mor Notes se test | tricks | "Stop! Notes dobara mat padho, 10 sawaal ka test lo" | 81s | 10 |
| 16 noon New Year wish card | ai_banao | "Tumhara New Year wish card, 2 minute mein, free" | 90s | 11 |
| 16 eve Galat UPI ₹5000 | tech_news | "Galat UPI pe ₹5000 gaye? Aise wapas maango" | 85s | 4 |
| 17 mor Flashcards | tricks | "Padha hua bhool jaate ho? No ratta, 2 minute flashcards" | 93s | 11 |
| 17 noon 2027 tracker | ai_banao | "2027 tracker mat khareedo, free mein banao" | 84s | 13 |
| 17 eve WhatsApp AI Muse mistakes | tech_news | "WhatsApp ka naya AI Muse: 3 mistakes mat karo" | 93s | 4 |
| 18 mor PPT 8 slide | ai_banao | "PPT pe 3 ghante mat do. 8 slide, 2 minute, free" | 97s | 11 |
| 18 noon Poster Claude se | tricks | "Poster ke paise mat do. Claude free mein bana dega" | 88s | 12 |
| 18 eve WhatsApp Muse 3 kaam | tech_news | "Stop! WhatsApp Muse se ye 3 kaam karwao" | 87s | 5 |
| 19 mor Presentation coach | tricks | "Presentation mein atakte ho? Tumhara free coach phone mein" | 98s | 8 |
| 19 noon Network gaya, free validity | news | "Network 24 ghante gaya to tumhe free validity, 1 January se" | 101s | 6 |
| 19 eve Scam ₹25,000 wapas | news | "Scam mein paise gaye? ₹25,000 tak wapas" | 110s | 9 |
| 20 mor Chhutti ka project | ai_banao | "Chhutti ka project? Ghar ke saaman se, 3 idea, free" | 111s | 10 |
| 20 weekly Bachche ki kitaab | ai_banao | "Bachche ki 10 page kitaab, 2 minute mein" | 90s | 2 |
| 20 noon 30 din plan | tricks | "Stop: 2027 resolution nahi, 30 din plan banao" | 98s | 11 |
| 20 eve 1930 pe 5 cheez (Part 2) | tech_news | "Scam hua? 1930 pe pehle ye 5 cheez bolo" | 90s | 8 |

### Jo bina views ke dikh raha hai (structure check)
- **Inline visuals fix hua:** pichhle hafte sirf 2/17 reels mein `v` tha, is hafte 20/22 mein (avg ~8 line/reel). Sirf viva (0) aur Aadhaar (0) mein nahi. Achha - jaari rakho.
- **News abhi bhi zyada:** tech_news/news **8/22 (36%)**, target 20% aur 13 Dec ka niyam "max 3-4/hafta" - follow nahi hua. Har shaam = news ho gaya, plus 19 noon bhi news. ai_banao 7 (32%, target 40%), tricks 7 (32%, target 25%).
- **ai_kamai 0, free_tools 0** is hafte. Website-se-kamai part 2 (6 Dec se pending) teesre hafte bhi nahi bana.
- **Paisa/scam cluster phir 4:** UPI fail (15), galat UPI (16), scam ₹25K (19), 1930 (20). Niyam max 2 tha. Sab official RBI/NPCI/I4C based the, lekin ek hi mood (paise gaye) baar-baar.
- **Hook repetition:** "Stop!" opening **6 baar** (14 mor, 14 eve, 15 noon, 16 mor, 18 eve, 20 noon) - "Warning:" hata to "Stop!" ne jagah le li. "___ mat do/mat khareedo" 3 baar. Ek opening max 2/hafta.
- **Same topic lagaatar:** WhatsApp Muse 17 eve + 18 eve (2 din back-to-back shaam). Ek trend pe ek reel, follow-up 3+ din baad.
- **Padhai cluster strong mila:** viva, video notes, notes test, flashcards, PPT, presentation coach, project - broad (har student/parent) + final cheez. 6 Dec ke hit pattern (PPT 1.1K) se match. Data aate hi isko verify karna.
- **Length creep:** 70-111s, avg ~89s; 3 reels 100s+ (19 noon, 19 eve, 20 mor). 60-120s rule mein hai, lekin 90s ke aaspaas rakho jab tak watch time na mile.
- Dukaandaar-only: 0. "Feature X free" announcement: 0 (Muse reels mein "kya kaam karwao" angle tha). Ye niyam follow ho rahe hain.

### Double down
1. **AI se banao - padhai/naukri/ghar** ki final cheez (PPT, notes, test, project, card). Hafte mein 8-9 (ai_banao + tricks mila ke), 40/25 split pe wapas.
2. Inline `v` har reel mein 6-12 line pe - is hafte ka standard.
3. Series (viva Part 2, 1930 Part 2) - continue, har part apne aap mein poora.
4. Naye saal window (25 Dec - 1 Jan): broad ghar/greeting + "1 January se kya badla" ek consolidated reel.

### Band / kam karo
- **News max 4/hafta** - shaam wali trending reel tabhi news jab sach mein sabke phone/paise ki deadline ho; warna trending AI/photo trend ka "free mein banao" angle lo (PLAYBOOK yahi kehta hai).
- **Paisa/scam/UPI max 2/hafta.** **"Stop!" opening max 2/hafta** (aur koi bhi ek opening max 2).
- Ek trend pe back-to-back do din reel nahi.
- Hafte mein kam se kam 1 ai_kamai (website client part 2 pehle) aur 1-2 free_tools (concrete output ke saath).

### Fix (Jayant ke liye) - IMPORTANT (5 hafte se pending)
- **Review abhi bhi andha hai.** (a) Meta token mein `instagram_manage_insights` + Page `read_insights` add karke regenerate karo (best), ya (b) vidIQ 24 Dec reset ke baad credits bache rahenge - lekin public views ke liye ~10-15 credit/hafta chahiye; review ke liye bachaa ke rakho.

### Agle hafte ke 5 topic ideas (post se pehle facts official source se verify)
1. ai_kamai: **Website client part 2** - demo ke baad rate kaise bolo + client ko live link kaise do (realistic math, guarantee nahi). 3 hafte se pending - is hafte pakka.
2. tech_news: **1 January 2027 se kya-kya badla - ek checklist** (SIM binding, network validity, ₹500 SMS etc. - sirf official notification wale, 29-31 Dec ko). Hafte ki main news reel.
3. ai_banao: **Interview ka "apne baare mein batao" jawab, free AI se, 60 second** - naukri broad audience, resume (1.1K) family; prompt + bolne ki practice. Sach: ratta nahi, apni baat.
4. ai_banao: **Shaadi/function ka WhatsApp video invite, free** - shaadi card (807) ka follow-up, sardi shaadi season; tool + free limit verify.
5. free_tools: **Google Lens se English form/notice ka Hindi matlab, bina typing** - har phone user; bank/sarkari form example (medical parcha nahi), concrete output = samjha hua form.

## Weekly review - 27 Dec 2026 (week 6: 21 - 27 Dec)

**Data source:** Graph API per-reel insights abhi bhi blocked (`(#10) Application does not have permission`, 94/94 reels) - 6 hafte se. Views = public play counts (vidIQ `ig_profile_reels`, 27 Dec ~21:15 IST, 10 credit; balance 75 -> 65, reset 24 Jan). Reach, avg watch time, shares, saves **nahi mile**. 27 Dec ki 3 reels sirf kuch ghante purani.

**Followers:** 45 (20 Dec) -> **50** (27 Dec, Graph API) = **+5** (pichhle hafte +4, +2, +8, +13). Media count 104.
**Posts:** 21/21 slot + 1 weekly (2nd account @jayantkeguides, Google AI Plus students) = 22, koi miss nahi, errors.log khaali. Jayant ka manual LMH Market Saarthi billing promo (24 Dec, 145s) 93 views.
**Views main (21 reels):** **2,223 total, avg ~106/reel.** 6 Dec hafte ka avg ~375 tha (5 reels 1.1K+). **Is hafte ek bhi reel 150 paar nahi** - sab 33-148 ki band mein. Matlab reels sirf pehle test pool (followers + thode non-followers) tak ja rahi hain, explore/reels feed mein push nahi mil raha.

| Reel | Pillar | Hook | Len | Views |
|---|---|---|---|---|
| 27 noon Gmail 15 GB full (series P2) | free_tools | "15 GB full? Pehle ye 3 free search karo" | 94s | **148** (kuch ghante) |
| 23 noon Interview: kamzori kya hai | tricks | "Tumhari kamzori kya hai? Tumhara jawab, 2 minute mein free" | 97s | **139** |
| 26 eve EMI phone lock 30 din (RBI) | tech_news | "EMI late? Phone lock sirf 30 din baad" | 104s | **135** |
| 21 mor Holiday homework time table P2 | ai_banao | "Aakhri 2 din ka rona band..." | 82s | 128 |
| 22 noon Interview: apne baare mein | ai_banao | "Apne baare mein batao? ..." | 80s | 128 |
| 22 eve ChatGPT Santa voice | tricks | "Christmas pe bachche ki Santa se baat, free" | 80s | 123 |
| 21 noon English form Hindi mein | free_tools | "Bank ka English form? 10 second mein Hindi" | 80s | 122 |
| 25 eve ChatGPT Indian English teacher | tricks | "ChatGPT ki Indian awaaz: free English teacher" | 92s | 120 |
| 27 mor Chapter 1 page revision | ai_banao | "Tumhara poora chapter 1 page mein..." | 102s | 120 (kuch ghante) |
| 22 mor Website client P2 (rate) | ai_kamai | "Free demo ke baad ₹2,000 aise maango" | 102s | 119 |
| 23 mor Budget sheet | ai_banao | "Salary 20 tareekh tak khatam?..." | 86s | 116 |
| 24 noon Interview: kyun rakhein | tricks | "Tumhe kyun rakhein? ..." | 104s | 116 |
| 26 noon Phone storage full (series P1) | free_tools | "Storage full? Photo delete mat karo..." | 101s | 116 |
| 24 eve New Year party link scam | tech_news | "Stop! New Year party ka ye link mat kholo" | 83s | 115 |
| 27 eve 1 January se 4 badlaav | tech_news | "1 January se 4 badlaav, ek kaam free sirf 31 tak" | 95s | 115 (kuch ghante) |
| 26 mor Haath ke notes -> PDF | ai_banao | "Tumhare 10 panne ke notes, 2 minute mein typed PDF" | 96s | 110 |
| 21 eve New Year AI photo trend | ai_banao | "Stop! 2027 trend ke liye app mat khareedo" | 93s | **80** |
| 25 mor Purani photo nayi | ai_banao | "Tumhari 30 saal purani photo, 2 minute mein nayi" | 96s | **59** |
| 23 eve Gemini Connected Apps Zepto cart | tech_news | "Gemini se Zepto cart, but pehle ye dekho" | 88s | **45** |
| 24 mor Bachat goal tab (budget P2) | ai_banao | "2027 mein ₹12,000 bachane hain? Sheet bata degi" | 106s | **36** |
| 25 noon Anchoring script backup line | tricks | "Stage pe atak gaye? Free AI ki 3 backup line" | 94s | **33** |

Pillar avg: free_tools 129 (3), ai_kamai 119 (1), tricks 106 (5), tech_news 103 (4), ai_banao **97 (8)**.

### Top 3 vs bottom 3
- **Top:** Gmail/phone storage (har phone user ka roz ka dard, "paid plan se pehle free" angle), interview sawaal series (naukri, broad, ek concrete jawab), EMI phone lock (official RBI niyam, paise + phone). Teeno mein dard pehle 3 shabd mein ("15 GB full?", "kamzori kya hai?", "EMI late?") aur sawaal-wala hook.
- **Bottom:** anchoring script (sirf jinko stage pe bolna hai - narrow occasion), bachat goal (budget sheet ka Part 2 - "kal wali sheet" pe depend, akele mein adhoora lagta hai), Zepto cart (Connected Apps = feature announcement + sirf metro quick-commerce users), purani photo (bahut creators kar chuke, naya kuch nahi), New Year AI photo trend (80 - trend late/saturated).
- **Card types koi farak nahi bata rahe:** har reel mein wahi hero/compare/crosses/steps/terminal/cta (+ big_number/list_scan/chat). Top aur bottom dono mein same set. Format sab reels ka ek jaisa hai - ye khud ek suspect hai (neeche).
- **Length:** top 3 = 94-104s, bottom 3 = 88-106s. Length se farak nahi dikha; lekin 6 Dec ke 1.1K hits 72-88s the aur is hafte avg ~94s hai (21 mein se 12 reels 93s+).

### Kya badla / kyun sab flat
- Ye **plateau** hai, kisi ek pillar ka flop nahi: 21 mein se 16 reels 110-148 ke beech. Koi pillar "lagaatar flop" ki definition (baaki se saaf neeche, 2+ hafte) poori nahi karta - ai_banao ka avg sabse kam hai par uske 3 bottom reels topic ki wajah se (sequel/saturated/trend late), pillar ki wajah se nahi. **PLAYBOOK pillars unchanged.**
- Suspects (data nahi, isliye test karna): (1) **hook template thakaan** - "___, 2 minute mein, free" is hafte **8 baar** (13 Dec se niyam: koi bhi opening max 2/hafta); (2) har reel ek hi visual template + ek hi awaaz/music, 3 reel roz - IG same-looking content ko kam push karta hai; (3) Part 2 reels jo Part 1 pe depend karti hain; (4) length creep ~94s.

### Double down
1. **Storage series** (phone -> Gmail -> Drive -> WhatsApp backup) - sabka dard, free fix, official Google help source. Har part apne aap mein poora.
2. **Interview sawaal series** - har hafte 1-2 (salary expectation, notice period, "koi sawaal hai?"), ek hi sawaal = ek reel.
3. **Sabke paise/phone wala official niyam** with date (EMI lock type) - max 2/hafta.
4. Hook = **dard wala sawaal 3-4 shabd mein** ("EMI late?", "15 GB full?") - top 3 ka common pattern.

### Band / kam karo
- **"2 minute mein, free" hook max 2/hafta** (is hafte 8). Alternate: sawaal-dard, galti ("Photo delete mat karo"), number ("15 GB").
- **Sequel jo pichhli reel pe depend kare** band ("kal wali sheet") - Part 2 bhi bina Part 1 dekhe samajh aaye.
- Narrow occasion (anchoring, sirf metro quick-commerce) aur saturated topic (purani photo restore, viral AI photo trend 2+ din late) - skip.
- Feature-announcement news (Connected Apps) - pehle se niyam hai, phir toota.

### Test agle hafte (plateau todne ke liye)
- **3 reels 60-75s** (baaki 80-95s) - same pillar mein compare.
- Hook pehle 1 sec mein bada on-screen sawaal + seedha result dikhao (pehle "after", phir steps).

### Fix (Jayant ke liye) - 6 hafte se pending
- Meta token mein `instagram_manage_insights` + Page `read_insights` add karke regenerate karo. Bina watch time/reach ke plateau ki asli wajah (hook drop vs share na hona) pata nahi chal sakti. vidIQ 65 credit bache (24 Jan reset) - sirf weekly review ke liye.

### Agle hafte ke 5 topic ideas (post se pehle facts official source se verify)
1. free_tools: **Storage series P3 - Google Drive ki sabse badi files 1 click mein dhundho** (28 Dec noon pe promise kiya hua; drive.google.com storage view, Google help source).
2. free_tools: **Storage P4 - WhatsApp backup Google storage kha raha hai? Video backup off karo** (WhatsApp/Google official help se verify ki backup ab 15 GB mein count hota hai ya nahi).
3. tricks: **Interview: "salary kitni chahiye?" ka jawab, free ChatGPT se** - range kaise bolo, sach (koi guarantee nahi), series ka next part.
4. ai_banao: **Naye saal pe resume update - pichhle saal ka kaam 3 line mein, free AI** - January hiring season, resume (1.1K) family; hook "2 minute free" nahi.
5. tech_news: **1 January ke baad: ye 2 cheez abhi check karo** (sirf jo niyam official notification se sach mein lagu hue - SIM binding / EMI lock follow-up; afwaah nahi). Agar koi naya official niyam na ho to skip karke trending AI angle lo.

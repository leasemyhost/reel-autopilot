# Reel Autopilot - Playbook (har scheduled run yahi follow kare)

Account: **Jayant Ke Guides** - Hindi/Hinglish tech, AI aur online kamai content, Tier 2/3 India audience.
Goal: roz 3 reels (har reel 1-2 min) (subah 9, dopahar 1, shaam 7 IST) - views aur followers badhana, bina fake engagement.

## Ek run ka kaam (ek reel)
1. `git pull`. `data/topics_log.json` aur `data/insights.json` padho (kya chala, kya nahi).
2. Agar `data/plan/<aaj ki date>.json` mein is slot ka title/angle hai to wahi topic lo (Jayant ne approve kiya hai);
   facts phir bhi verify karo, jo verify na ho wo hata do. Warna:
   **Topic research** (WebSearch, 4-8 searches): pichhle 48 ghante ke AI/tech news, naye free AI tools,
   Instagram/YouTube India par trending tech topics, aur "online kamai / AI se kaam" angles.
   - **TRENDING PEHLE (Jayant, 7 Dec):** topic aisa jo India mein ABHI (pichhle 24-72 ghante) trend kar raha ho.
     Har run mein pehle ye searches karo: "India trending news today", "Google Trends India today", "tech news India
     today", "AI news today", "WhatsApp/UPI/Aadhaar/SIM/phone new rule", "ChatGPT/Gemini/Claude new feature this week",
     "viral AI trend Instagram India". Jo cheez kai sources mein aaj-kal dikh rahi hai, wahi trend hai.
     - Trend ko apne niche (AI/tech/phone/paise/naukri) se jodo + viewer ka fayda nikalo ("is trend se TUM kya kar sakte
       ho / kya bacha sakte ho"). Viral AI photo/video trend ho to "free mein kaise banao" angle.
     - **Shaam (7 baje) wali reel hamesha trending topic.** Subah/dopahar mein bhi trending mile to wahi lo; na mile tabhi
       evergreen (AI se banao) pillar.
     - Trend ka source + date spec ke `"trend"` field mein likho (jaise `"trend": "WhatsApp SIM rule - TOI 6 Dec"`).
       3 din se purani khabar trending nahi hai. Afwaah/unverified viral claim pe reel nahi - sirf official/badi news.
     - Hook mein trend ka naam/word pehle 2 sec mein (log wahi search/dekh rahe hain), caption + hashtags mein bhi.
   - Pichhle 30 din ke topics_log se repeat mat karo.
   - `data/learnings.md` sabse pehle padho. Abhi tak sabse strong (6 Dec review): **"AI se banao" - viewer ke haath
     mein ek final cheez, BROAD audience ke liye** (naukri email 1.1K, PPT 1.1K, QR menu 1.2K, shaadi card 807, resume
     1.1K) + **sabke phone/paise wali news with deadline** (WhatsApp SIM binding 1.1K). "Feature X ab free" announcement
     5/5 flop; **dukaandaar-only tools 8/9 flop** (bill, catalog, auto-reply, logo, quotation... 125-195).
   - Pillars (weight, 6 Dec update): (a) **AI se banao / kaam / kamai** - naukri (resume, email), padhai/office (PPT,
     project), ghar (card, invite), website + pehla client (realistic, bina guarantee) 40%, (b) Claude/ChatGPT/Gemini ka
     trick jo ek concrete result de 25%, (c) **tech/AI news jo HAR phone user ke paise/phone/naukri ko affect kare**,
     deadline ya khatre ke saath (official source only) 20%, (d) FREE AI tool - **sirf tab jab hook mein banne wali
     cheez ho**, feature announcement nahi 15%. Sirf AI/tech niche - personal/food/travel nahi.
   - **Dukaandaar-only topics max 2 per hafta** (6 Dec: 9 mein se 8 flop). Audience test: "kya ye har 10 mein se 5
     followers ke kaam ka hai?" Nahi to topic badlo. Hook template repeat mat karo ("Tumhari dukaan ka ___" band).
   - Website theme hafte mein 1 baar (naya angle). Narrow audience (sirf students/paid users) aur abstract agent topics kam.
   - "Free" claim tabhi jab official source se verified ho (pricing page, official blog). Limit/condition reel mein bolo.
   - Har fact jo reel mein jaaye, uska source verify karo. Agar pakka nahi to reel mein mat daalo.
3. **Script** (`.claude/skills/ig-reel` ka process): 3 hooks likho, `hookscore.py` se score, best chuno.
   **VIEWER KA FAYDA (sabse pehla niyam)** - har reel aise samjhao ki dekhne wale ko lage "is reel se MERA faayda hua":
   - Topic chunne se pehle ek line likho: *"Ye dekhne ke baad viewer ___ kar payega / ___ bachayega"* (paisa, time,
     mehnat, naukri/kamai ka mauka). Ye line saaf na bane to topic badlo. Isko spec ke `"benefit"` field mein daalo.
   - Hook mein viewer ka fayda ya dard: "Aapke ₹2000 bachenge", "Ghanton ka kaam 2 minute mein" - tool ka naam baad mein.
   - "Aap/tum" bhasha: "tum ye karo", "tumhare phone mein" - "ye tool aisa hai" wali lecture nahi.
   - Har step itna saaf ki viewer reel rok ke wahi kar sake: kaha click, kya likhna (exact prompt/button naam).
   - Ek asli example dikhao (pehle vs baad): bina tool 1 ghanta → tool se 2 minute.
   - Limit/sach bhi viewer ke fayde ke liye bolo ("free mein roz 3 hi milenge, isliye pehle ye karna").
   - Follow ki wajah viewer ka fayda ho: "Roz aisi ek trick jo tumhara time/paisa bachaye - follow karo".
   - Caption ki pehli line bhi fayda bole, feature nahi.

   - **Hook 3 second mein**: pehli line 8 shabd se kam, pehle 3 sec mein poori bol di jaye. Hero card t=0 se dikhe.
   - **Ek screen = ek idea**: har `cap` max 6-7 shabd, max 2 `[keyword]`. Lamba point ho to do lines mein todo.
   - **1-2 minute (60-120 sec)** - Jayant ka naya niyam: 20-32 lines, 10-14 sections, saari `hi` lines milakar
     ~650-1150 Devanagari akshar (bina space). Sadachbia ~10 akshar/sec bolti hai. `--estimate` WARNING de to theek karo.
     Lambi reel mein bhi har line ek idea; har 6-8 sec mein naya card/visual aaye, warna log scroll kar denge.
     Beech mein (~40-50%) ek "re-hook" line daalo ("par asli trick ab aati hai...") taaki log ruke rahein.
   - **Bade, bold text**: card text chhota aur kam (har item 3-4 shabd). Choti detail card mein mat thoonso.
   - **Aakhri line hamesha** (voice mein): "ऐसे ही ट्रिक्स के लिए, जयंत के गाइड्स को फ़ॉलो करना न भूलें।"
     Ye `tools/spec_rules.py` khud jod deta hai - CTA line iske theek pehle rakho, follow ko do baar mat bulwao.
   - **FOLLOW KI WAJAH (har reel, Jayant 7 Dec - har reel pe followers chahiye):**
     - Open loop: reel ke beech/aakhir mein agla hissa ka vaada jo sach mein aayega - "iska part 2 (asli prompt / 2nd
       tarika) kal 7 baje" - aur `data/series.json` mein likho taaki agla run use banaye. Hafte mein 2-3 series.
     - Profile visit trigger: "aise 50+ free AI tricks profile pe hain" (sirf tab jab sach ho).
     - Follow line mein specific fayda: "roz ek AI trick jo tumhara time/paisa bachaye" - generic "follow karo" nahi.
     - Comment trigger: ek seedha sawaal ("tum kis kaam ke liye use karoge? comment karo") - comments reach badhate hain.
   - **Aakhir mein saaf CTA**: comment keyword, jaise `Comment mein "REEL" likho` + Follow. Agar
     `data/dm_automation.json` `"enabled": true` ho to CTA hamesha wahi keyword (`cta_hi` / `cta_cap`, "Comment karo AI")
     - guide page khud ban jaata hai. `"enabled": false` hai to DM/link ka vaada mat karo - bolo "agla part isi pe banega"
     ya "comment karo, sabko reply karunga" (Jayant khud reply karte hain).
   - `hi`: poora Devanagari Hindi (English shabd bhi Devanagari: "वेबसाइट", "एआई") - ye voice padhegi.
   - `cap`: Roman Hinglish caption, 2-3 keywords `[Bracket]` mein (bracket ke baad punctuation mat lagao).
   - Income/number claims: sirf math/example ("₹10,000 x 10 = ₹1 lakh"), kabhi guarantee nahi.
     Kisi asli insaan/brand ke naam se jhoothi baat ya fake testimonial nahi.
4. **Spec** `specs/pending/<YYYY-MM-DD>-<slot>.json` likho (format: `specs/example-ai-website.json`, `"slot"` field zaroori).
   **Thumbnail (CTR)** - 3 fields:
   - `"cover"`: 2-4 shabd, curiosity/benefit, 1 `[KEYWORD]` CAPS mein (jaise `"Recording sunna [BAND]"`, `"Ye AI [FREE] hai"`).
     Hook line copy mat karo - thumbnail scroll rokne ke liye hai.
   - `"cover_badge"`: chhota tag, jaise `"ChatGPT NEW TRICK"`, `"100% FREE"`, `"5 AI TOOLS"`.
   - `"cover_sub"`: benefit ek line, max 5 shabd (`"Audio daalo → notes ready"`).
   Thumbnail post ke waqt `posted/<id>/spec.json` se dobara banta hai.
   **Google ke liye guide page (guide.jayantkeguides.in) - 2 fields aur, har spec mein zaroori:**
   - `"seo_title"`: jo log Google pe search karte hain, wahi shabd (Hinglish/Hindi), 50-65 akshar.
     Jaise `"Fresher Resume Kaise Banaye Free AI Se - Mobile Par 5 Minute Mein"`. Blog style: "Kaise Banaye/Kare",
     "Kya Hai", main keyword shuru mein. Clickbait/jhooth nahi. (Ye guide page ka H1 + Google title banta hai.)
   - `"seo_desc"`: 140-160 akshar, Google result ke neeche dikhne wali line - fayda + kya milega (prompt, steps) +
     "Hindi mein". Jaise `"Experience nahi hai? Free Gemini app se mobile par 5 minute mein fresher ka 1 page resume PDF
     banao. Ready prompt, 3 zaroori checks aur aam galtiyan Hindi mein."`
   - `"article"`: 600-900 shabd ka ORIGINAL guide (Hinglish, simple), reel se zyada detail:
     1) ye kya hai + kiske kaam ka, 2) zaroori cheezein, 3) step-by-step (exact button/menu naam), 4) copy karne layak
     prompt(s), 5) 3 aam galtiyan, 6) FAQ - 3 sawaal-jawab jo log sach mein Google karte hain, 7) limit/sach (free limit,
     guarantee nahi). Paragraphs ke beech khali line. Copy-paste kisi aur site se nahi - apne shabdon mein, facts verified.
     (Ye page AdSense aur Google ranking ke liye hai - patla content reject hota hai.)
   6-8 sections, har section 2-3 lines, alag-alag card types (engine/cards.py ki docstrings dekho):
   hero, list_scan, terminal, chat, stats, crosses, compare, steps, big_number, cta (aakhri section hamesha cta).
   Card text chhota rakho (30 chars se kam best). `caption` field mein poora Instagram caption
   (`.claude/skills/ig-caption/caption.py` se lint: pehli line hook, value lines, CTA keyword, 3-5 hashtags).
   - **Trending tags/keywords** (2-3 searches): is topic ke liye abhi India mein kya search/trend ho raha hai
     (tool ka naam, "free", "AI tools", Hindi keywords). Caption ki pehli 2 lines mein 2-3 search keywords
     naturally daalo (IG search keywords se rank karta hai). Hashtags 3-5: 1 broad (#aitools), 2 niche
     (#chatgpthindi, #aitoolsforfree), 1-2 topic-specific/trending (tool ya event ka naam). 30 hashtags spam nahi.
5. **Layout check** (is cloud se Gemini block hai, isliye voice yahan nahi banti):
   `python3 tools/build_reel.py specs/pending/<id>.json build/<id> --estimate --preview` ->
   `build/<id>/preview/sheet.png` aur `cover.jpg` Read karke dekho: text kat to nahi raha, overlap nahi, captions sahi,
   har screen pe ek hi idea. Galti ho to spec theek karo.
6. `data/topics_log.json` mein topic append. Commit + push (`git -c push.negotiate=true push`). `build/` commit mat karo.
   Push ke baad video turant banwao (GitHub cron kabhi-kabhi miss hota hai):
   `gh api -X POST repos/leasemyhost/reel-autopilot/actions/workflows/build.yml/dispatches -f ref=main -f 'inputs[slot]=<slot>'`
7. GitHub Actions:
   - `build.yml` post se **2 ghante pehle** (07:00 / 11:00 / 17:00 IST): Sadachbia voice (Gemini) -> render -> checks -> ready artifact.
   - `post.yml` **exact time** (09:00 / 13:00 / 19:00 IST): ready reel sirf **@jayantkeguidess** par -> `posted/<id>/meta.json`.
   - **@jayantkeguides (purana 17.6K)**: hafte mein sirf 1 reel, slot `"weekly"` (Ravivar). Topic us hafte main account
     wale kisi bhi reel se ALAG hona chahiye (data/topics_log.json dekho). Same reel dono accounts pe kabhi nahi.
     Time Claude scheduled task (8:56/12:56/18:56) dispatch karta hai, kyunki GitHub cron is repo pe nahi chalta.
     Ready reel na mile to wahi build + post kar deta hai (fallback).
   - Isliye ye Claude run slot se kam se kam 3 ghante pehle spec push kare (05:20 / 09:20 / 15:20 IST).

## VIDEO STYLE v3 - motion graphics (Jayant, 13 Dec 2026: "abse video aisi honi chahiye")
Engine `engine/v3.py` ab default hai (spec mein `"style": "v2"` likhne par hi purana dark style). Har LINE = ek scene:
- Upar: chhota kicker + **BADA headline** + sub. Headline `cap` ke `[keyword]` se banta hai: `[ ]` se pehle ke shabd = kicker,
  `[keyword]` = BADA orange headline (1-2 shabd!), baad ke shabd = sub. Isliye har `cap` mein EK chhota punchy `[keyword]` rakho
  (jaise `Background hatane ke [Paise] mat do`). `Step 1:` wali line pe apne aap "STEP 01" pill lagta hai.
- Beech: animated visual section ke card se apne aap: hero/steps/list -> checklist ticks, terminal -> typing terminal,
  "likho/prompt/bolo/search" wali step line -> prompt box mein typing + cursor click, stats/big_number -> counter,
  negative line (nahi/mat/galti/pehle/limit/scam/sach...) -> ORANGE scene + X/!/clock icon tile + circle-wipe transition,
  pehli line -> icon tile (focus brackets), aakhri line -> Instagram end card + SAVE/FOLLOW + confetti.
- Neeche: 3-3 shabd ke caption chunks, bolte hue shabd pe highlight pill.
- Zaroorat ho to kisi line pe khud visual do: `"v": {"type": "chat", "title": "Gemini", "text": "..."}` /
  `{"type": "terminal", "rows": [..]}` / `{"type": "check", "items": [..], "upto": 2}` / `{"type": "count", "from": 0, "to": 500, "label": ".."}` /
  `{"type": "icon", "sym": "₹"}` / `{"type": "no", "sym": "x"}`.
- Pacing: har line 2-4 sec ki ho (lambi line = boring scene). 1-2 min ke liye ~22-30 lines.

## Weekly review (Sunday run)
`data/insights.json` padho: views, reach, avg watch time, shares, saves. Top 3 aur bottom 3 reels ke hooks/topics
compare karo, `data/learnings.md` update karo (kaunse pillars, hooks, lengths chal rahe hain). Agle hafte usi hisaab se.

## Rules
- Copyrighted music/images nahi. Sirf engine ke apne visuals aur khud ke SFX/music.
- Kisi real person ki photo/awaaz nahi. Fake reviews/testimonials nahi.
- Medical/legal/financial investment advice nahi.
- Agar koi step fail ho (TTS quota, render error), queue mein kuch mat daalo aur `data/errors.log` mein likh do.

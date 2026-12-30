# InnerView: post factory

A second Facebook page (user, 2026-12-14), separate from The Unfolded (`~/unfolded-posts`). Everything on it goes **inside something** and shows what is happening there: bodies, animals, chemical
reactions, trees, machines, food, the Earth. **Not only the human body, but always an inside view** (user). The page is called **InnerView** (user, 2026-12-14; `BRAND` and `TAGLINE`
in `scripts/common.py`). Profile and cover pictures: `assets/page/`, drawn by `scripts/brand.py`. Claude writes all text, Google Flow makes the visuals, ElevenLabs the voice, scripts the rest. **The user posts by hand.**

Rules marked (Unfolded) are the user's rules from the other page, carried over because they asked for "the same".

## Daily batch: "create today's posts" = 2 reels, every day (user, 2026-12-14)
**Reels only** (user, 2026-12-19): no image posts on this page any more.

| Piece | Subject |
|---|---|
| Reel 1 | the best rising trend that has a real inside view; none usable = the next step of the loop |
| Reel 2 | the next step of the loop |

Two different subjects a day, from two different fields.

1. `python3 scripts/news.py history`: everything made so far. **Nothing repeats**, not even reworded. Check `~/unfolded-posts/registry.jsonl` too: don't retell one of its stories.
2. **Trends** (Chrome, `https://trends.google.com/trending?geo=US`, past 4 hours, then past 24 hours). Read volume, direction and start time. Usable = **still going up**, 10K+ (biggest first), with something
   happening inside it that can be sourced (a storm, an animal in the news, a food, an eruption, a gadget). Never a private person's or celebrity's illness, a tragedy, breaking medical news or politics.
   Put the search in `"trend"`. Backup without Chrome: `python3 scripts/news.py trends` (shows no direction, so ask the user).
3. **The loop** for reels without a trend: human body → animals → chemical reactions → trees and plants → everyday objects → food and cooking → Earth and planets → tiny life → round again. Put the step in
   `"topic"` (a trend reel has none); build.py refuses the wrong one. What's next:
   `python3 -c "import sys; sys.path.insert(0,'scripts'); import build; print(build.next_topic(build.registry()))"`
   Ideas (check them like any fact): why a paper cut hurts; how a gecko's foot holds on; inside a lit match; how water climbs a tree; inside a lock as the key turns; a popcorn kernel before it pops;
   inside a volcano; what yeast does in dough. Pick things everyone has seen from the outside and never from the inside.
4. Check the facts, then write `posts/reels/<YYYY-MM-DD>-<N>-<slug>/script.json`. The number is the highest `number` in `registry.jsonl` + 1; the first is 1.
5. `python3 scripts/build.py` → `inbox/FLOW_BATCH.md`. Make the visuals (see Flow), import them.
6. Look at every picture that has a label and set each `"point"`.
7. `python3 scripts/build.py` again → `reel.mp4`, `thumbnail.jpg`, `caption.txt` (short), `caption-long.txt`, `keywords.txt`.
   Build reel 1 before reel 2 if both are on the loop, because each one moves it a step.
8. Look at frames across each reel before calling them ready. Every ring must sit on the right spot.
9. Report: the subjects (trends with volume, direction and start time), sources, posting times, clips used, and the **AI label reminder**.

## Facts must be 100% correct
- **Established science only**, checked in this session against one reliable source: an agency (NASA, NOAA, USGS), a university, a museum, a botanic garden, Britannica, a textbook, a peer-reviewed paper or review.
  **Health and the body**: NIH/NCBI, MedlinePlus, NHS, CDC, WHO, Mayo Clinic, Cleveland Clinic, Johns Hopkins or a medical textbook. No blogs, AI pages, shops or wellness sites. If it hedges or looks doubtful, check a second.
- Every claim needs its **exact supporting sentence** in `"sources"`. Go line by line (spoken lines, labels, captions) before any Flow or voice work. No quote = fix it or cut it.
- Numbers as in the source, with "about" or "up to" where it says so. Give US and metric units.
- **Name the proof** where the reel uses a study: who did it, how many people, and "in mice" or "a small study" if so. Textbook knowledge needs no named study.
- **Never medical advice**: no diagnosis, no treatment or cure promise, no doses, no "doctors don't tell you". First aid only as the source gives it.
- **Danger signs**: if the subject can be serious (a head injury, chest pain, a deep cut, fainting), the long caption says when to get help, from the source. The reel doesn't make it look harmless.
- Don't frighten people and don't shame bodies, weight or habits. No before/after bodies.
- **Own words**: never copy a sentence. build.py rejects 10+ words in a row from a quote.

- **Nothing dangerous to copy**: no recipes, amounts or steps for harmful chemical reactions, and no "try this" with fire, electricity, medicines or household chemicals.

## The style (from the user's 3 reference reels)
Notes: `inbox/reference-videos/ANALYSIS.md`, with sheets `reel2-1-head-bump.jpg`, `reel2-6-fat-loss.jpg`, `reel2-7-poor-sleep.jpg`. They belong to The Brain Maze: borrow the style, **never their name,
logo, wording, exact shots or the same three stories**.
- **Cause → effect, going inward**: the outside everyone knows → it opens up → the layer below → the smallest part that does the work → back outside, now understood.
  Body: skin → tissue → cell. Tree: bark → wood → the tiny tubes. Match: flame → match head → molecules. Lock: door → barrel → pins.
- **Every shot is a real moving clip, not a zoomed still** (user, 2026-12-14, from `https://web.facebook.com/reel/1190002903538937`, The Brain Maze, "Your Saliva Helps Heal Wounds": about 15 shots in 67 s, all video).
  In each shot something *happens*: a drop falls and the camera dives into the cut until we're among the cells; cells spray out signals; a molecule turns and locks into its receptor; a hand rotates. Plan for each beat what moves
  (the thing itself, plus one slow camera move) before writing its prompt. A still with a slow zoom is only the emergency fallback, and the report says so.
- **One change per shot**, a new picture every 2.5–4 seconds, each clearly different in scale: whole, part, layer, cell or molecule.
- **Labels**: a pale yellow word types itself on with a dashed line to a ring on the exact spot. 2–4 per reel, the real name of the thing just spoken.
- **The reels must look like the references, not like The Unfolded** (user, 2026-12-14). Built into `scripts/reel.py`: cream subtitles a phrase at a time in a rounded font, the spoken word in **green** (user; not The Unfolded's big gold words),
  our small see-through IV logo top right (user: no page name at the top), hard cuts (no fades). For the pictures: full frame, very close, realistic and wet or rough like the real thing, never a flat diagram, an object floating on
  an empty background, or a wide landscape (a first shot from the outside is fine). Open `reel2-1-head-bump.jpg` before writing the prompts, and compare the finished frames with it before calling a reel ready.

### Two kinds of reel (`"series"`)
| `series` | For | Order |
|---|---|---|
| `inside view` (the usual one) | What happens inside when… | Hook on the outside → step by step inside → the body's answer → the payoff |
| `head to head` | A real study with two groups, or two things compared inside (sleep, a ripe and an unripe banana) | Hook → cutaway shots → the two-group panel counting up → what it means |

Use `head to head` at most once a week. Its panel is drawn by `scripts/graphics.py`: beats with `"media": "graphic"` and `"step"` 1, 2, (3), "all", in that order; ordinary picture beats may stand between them.
```json
"graphic": {"left": {"name": "8.5 hours", "prompt": "..."}, "right": {"name": "4.5 hours", "prompt": "..."},
            "rows": [{"label": "Insulin response", "left": 100, "right": 70, "unit": "%", "as": "ring", "tag": "-30%"}, {"label": "...", "left": 7, "right": 4, "as": "dots"}]}
```
2–3 rows; `"as"`: number, ring (percent), dots (small counts). If the same people did both conditions, the names say so ("same people, 4.5 hours").

## script.json
```json
{"number": 1, "title": "5-8 words", "series": "inside view", "topic": "human body", "hook": "question",
 "beats": [{"text": "spoken line", "media": "video|same|image", "prompt": "Flow prompt", "ref": "<page with a real picture>",
            "label": "NERVE ENDING@nerve", "point": [0.52, 0.44]}],
 "caption": "...", "caption_short": "...", "hashtags": ["#A", "#B", "#C", "#D", "#E"], "keywords": ["5 search phrases"],
 "sources": [{"name": "...", "url": "...", "quote": "exact sentence"}]}
```
- **30–45 seconds, never over 45** (Unfolded): **75–95 words in 8–11 beats**, ending included. build.py checks it.
- **label**: `TEXT@word`, up to 22 letters; it appears when that word is spoken. **point**: where the ring goes on the picture, as a share of its width and height from the top left.
  Set it after the picture exists; it follows the slow zoom. Best between 0.2 and 0.6 from the top, so it stays clear of the subtitles; not in the top right corner, where the logo is.
- **No sound effects and no music, only the voice** (user, 2026-12-14, like the references). Numbers as spoken words.
- **Every reel has a voice, and not The Unfolded's.** Two female voices take turns (see Voice).
- The logo is automatic. So is the silent 3-second ending, this page's own (user: not the same as The Unfolded's): the last picture opens in the V shape of the logo, through orange, teal and navy into full white, and the IV logo builds itself from the inside out
  (`scripts/outro.py`). End on a clear, strong picture, because that is the one that opens. **No call to action** in the voice.

### The first 3 seconds (Unfolded)
Beat 1 is the hook: 12 words at most, the surprise in the first 8, its type in `"hook"`, never the same type twice in a row (build.py checks).
| `hook` | Style (write a new one every time) |
|---|---|
| `question` | "Why does a paper cut hurt more than a deeper one?" |
| `try it` | "Press your thumbnail. Watch it turn white." |
| `right now` | "Right now, your stomach is replacing its own lining." |
| `warning` | a wrong belief, corrected |
| `result` | the astonishing result first |
| `contradiction` | two things that can't both be true, but are |
| `character` | the organ speaks; once a week at most |

These lines show the style and aren't checked facts. Write 5 openings in at least 3 types and keep the strongest. The hook is sourced like any fact, and the reel answers it. The first picture shows exactly what it names.

### Narration: like a person, not a machine (Unfolded)
A friend explaining something fascinating to one curious person. Read it aloud before saving.
- Mix the rhythm: a longer flowing sentence, then a three-word one. Don't open beat after beat with "And", "But", "So", "Then".
- "You" and "your", contractions, plain verbs, one or two small honest reactions. Say the plain thing first, the medical word second ("a pool of blood under the skin, a hematoma").
- Hold the answer back until the last third; a turn around the middle; the last line answers or echoes the first.
- No stock AI phrases: "Meet the…", "X is the secret", "It's not X, it's Y", "Here's the thing", "Imagine a world", "mind-blowing", "nature is amazing", neat groups of three, a moral at the end.
- Compare with the last three scripts: no two with the same shape. No invented personal stories.

### Captions (Unfolded): the user picks one when posting
- `caption_short`: 1–2 sentences, 30 words at most: a thought from the reel's own science that stays in the head and makes people comment. Not a summary, not a life lesson.
- `caption`: 160–220 words, short paragraphs: the surprise → what you would see or feel → why, with one everyday comparison → a stranger detail → when to get help, if it can be serious → a science question
  people can answer. No source links, no emojis, no asking for likes, shares or comments.
- **5 hashtags** (2 on the subject, 2 on the field, 1 broad; no #viral or #fyp). **5 keywords**, measured with `python3 scripts/news.py keywords "<subject>" "<candidate>" ...`: the subject, the question people
  type, the fact as a search, a related term, a broad term. At most 2 repeat the hashtags.

### Reel cover: `"thumbnail"` in script.json → `thumbnail.jpg` (user, 2026-12-15: every reel gets an eye-catching cover; replaces the 2026-12-14 "no covers" rule)
**No text and no logo on the cover** (user, 2026-12-15): no title, no words, no labels, no IV logo. `scripts/thumb.py` (build.py runs it after the reel) puts the strongest, most eye-catching **inside** picture
full frame, nothing added. For the body, pick a cutaway that shows the outside and the inside at once. `"thumbnail": {"image": "img/b6.png"}` (a beat still).
- The picture must do all the work: bold colour, one clear subject, sharp, not gory. Look at the finished cover. Redo: `python3 scripts/thumb.py posts/reels/<dir>`.
- In Business Suite: upload thumbnail.jpg as the reel's cover ("Edit cover" / "Upload image").

## Pictures
- **The inside must be right.** Before writing a prompt, look at a real cutaway, diagram or photo (a university, a museum, NIH, OpenStax, a maker's drawing) and describe it: which parts, in which order, what colour and
  shape, what is next to what. Put that page in `"ref"`. Look at it, never copy or upload it unless its licence allows.
- build.py adds the style to every prompt (hyper-realistic 3D macro cutaway, full frame, clean, not gory, no text). Write what is seen, where it sits in the frame, the scale and the light. Keep the main thing in the upper
  half, away from the captions.
- **Not gory** (Facebook limits such reels): no open wounds in real skin, no gore, no real surgery, no cut-up real animals: bodies and animals as see-through or cutaway models. Blood as clean 3D cells. No nudity, no suffering people or animals.
- Keep one look through a reel: same light, same colour for the same tissue. If a shot isn't to scale or is simplified, say so in the long caption.
- In Flow, compare each picture with its ref and remake it until it matches: chambers of the heart, layers of the skin or bark, number of legs, parts of the lock.
- Real pictures: `scripts/fetch_image.py` accepts only public domain, CC0, CC BY and CC BY-SA from its list of sites, and adds the credit. Any doubt = a Flow image.

## Flow
- **5 clips per reel = 50 credits, and every beat moves** (user, 2026-12-14). One 8-second clip runs through two spoken lines: the first beat is `"media": "video"`, the next one `"media": "same"` (no prompt; the clip runs on without a
  cut, and build.py fits its length to both lines). Best as a **dive**: first frame = the still of the first line, last frame = the still of the second, and the camera flies from one into the other (engine → inside the exhaust pipe).
  Check every second of a clip before using it: a dive's middle can grow stray parts or break things open. Then cut the good stretches out with ffmpeg instead, one file per beat (`img/bN.mp4`, all `"media": "video"`); one clip with two
  good stretches covers two beats. This is how the turbo reel (No. 1) was made. Say in the prompt "nothing breaks or appears, no sparks".
  A clip may also run backwards (a hair rising instead of sinking). On a new account, upload the stills first (`inbox/flow_upload/`).
  Use Veo 3.1 Lite (10 credits) and name it in the prompt. A label on a moving clip stays where it is on screen, so put it where the camera rests.
- **Credits**: The Unfolded has its own Flow account now (user), so don't save any for it. One account gives 50 a day, enough for one reel: make reel 1, **stop**, and wait until the user has opened their other Flow account for reel 2.
  **Never buy credits** or click anything that costs money, and don't use the separate "AI credits" without asking.
  For a clip, get the still right first, then animate that still if Flow allows. One continuous move, no speech.
- A new Flow project per day ("InnerView YYYY-MM-DD"), so the files never mix with The Unfolded's. Paste each block of `inbox/FLOW_BATCH.md` as one message, check every picture inside Flow, redo only the bad
  ones, delete rejects, then "Download project" once.
- `python3 scripts/flow_import.py ~/Downloads/<export>.zip`, look at `inbox/flow_sheet.png`, fix wrong pairs in `inbox/flow_map.json`, then `python3 scripts/flow_import.py --apply`. Delete the zip.
- Chrome work needs a session started with `claude --chrome`. If Flow asks to buy credits or shows an error, stop and ask.

## Posting (by the user, Meta Business Suite; same audience order as The Unfolded: USA, Europe, Canada and Australia)
Both reels go out **within one day of the audience's (US) day** (user, 2026-12-15: "4 posts within today" means the audience's today; in Sri Lanka it spans two calendar days).
The same two times every day, so it's easy to schedule. Both are set in Business Suite in one go.
| Piece | Sri Lanka | US East | US West | UK |
|---|---|---|---|---|
| **Reel 1** | 22:30 | 12:00 | 09:00 | 17:00 |
| **Reel 2** | 06:30 (next day) | 20:00 | 17:00 | 01:00 (next day) |

Why: US lunch break for the first reel, US evening for the second, 8 hours between the reels, and 30-60 minutes away from The Unfolded's weekday slots. They rest on the
general studies named in The Unfolded's playbook, not on this page's own numbers, so after 2–3 weeks move them to what Insights shows.
Start the session by about 18:00 Sri Lanka time, so reel 1 is checked before 22:30.

Slots after midnight are dated the next calendar day in Business Suite. A trend piece takes the next open slot once it's ready.
Winter times; US clocks change on 14 March 2027 (then every US time is 1 hour later than shown), Europe's on 28 March.
Remind the user each time: paste the keywords, and **turn on the AI label** (realistic AI pictures and voice).

## Voice
**Two women take turns, one reel each** (user, 2026-12-14: female voices, different from The Unfolded's, that fit explaining): **Matilda** (calm, knowledgeable) and **Bella** (warm, clear), both American, Eleven
Multilingual v2 (`VOICES` in `scripts/build.py`, which picks the next one and evens out the volume). Samples: `inbox/voice-samples/`. They use the **same ElevenLabs account and credits as The Unfolded**. If the API fails, build.py writes `VOICE_SCRIPT.txt`: the user makes it on the
website, saves it as `voice.mp3` in the reel folder, and the script times the captions from it.

## Rules
- `.env` is a link to `~/unfolded-posts/.env`, so the keys live in one place. Never print, copy or commit them.
- Never post to Facebook or change the page. Commit or push only when the user asks.
- build.py writes `registry.jsonl`; don't edit old entries.
- The scripts are copies: a fix in one repo doesn't reach the other. If a shared script has a bug, tell the user so both get fixed.

# The Unfolded — post factory

> **Trial, 17 Dec 2026 – 3 Jan 2027: read `TRIAL_2026-12-17.md` first; where it differs, it wins.** On 4 Jan 2027, check the results as it says and ask the user what to keep.

Facebook page "The Unfolded" (Science & Tech, bio "Discover something extraordinary. Every single day.").
Claude writes all text (picks, captions, headlines, scripts, Flow prompts). Google Flow makes all visuals (images free;
video clips use Flow credits). Scripts do the mechanical work. The user posts the finished files by hand (no Facebook API).

## Daily batch: "make today's posts" = 2 reels + 1 image post + 1 space animation, every day
**Text posts are OFF** (user, 2026-12-13): don't make any until the user turns them on again. The rules and old files stay for then;
skip every text-post step (the space animation uses its slot).
Set by the user on 2026-12-08, from 2026-12-09 (was 4 posts + 2 reels on weekdays, 3 + 2 on weekends). Why: Insights on 2026-12-08 showed
photo posts averaging about 4 views each (130 posts in 30 days) while reels reached 200–5,600 people, 99.7% of them non-followers.

| Every day | What |
|---|---|
| 2 reels | the trend reel and the series reel (below) |
| 1 image post | a trend post if step 1 finds a usable trend (news or fact, whichever suits it); otherwise a normal post (news or fact) |
| 1 space animation | a silent 8-second clip made with the spare 10 credits, only when the 4 reel clips came out well (see "Space animation") |
| ~~1 text post~~ (OFF) | a science question for the audience to answer (see "Text post") |

- **Test, then adjust**: after 2 weeks, compare views and comments per piece in Insights against the 2026-12-08 baseline.
- Never invent or stretch a topic to make a trend post.
- **Topics that win** (Insights, 2026-12-08): the two reels that took off were one simple, extreme claim tied to something everyone knows
  ("five times hotter than the Sun's surface", "a real Tatooine with two suns"). The audience is mostly men aged 35–64 in the US, UK, Australia
  and Canada. Within each series and post, pick the topic with the most instant "wow", and lean toward space, extreme weather and nature's records.
- **Reels: 2 a day** (user, 2026-12-05):
  1. **Trend reel**: the rising science topic with the **highest search volume in the USA** right now, told in the series that fits it best
     (see "The 10 reel series"). Science means tech, physics, chemistry, biology, space, the brain and body, nature, new experiments.
     No usable US science trend: pick a strong topic instead, in its best series. Don't take reel topics from other countries.
  2. **Series reel**: a strong normal topic (not a trend), one step a day through this 11-day loop (user, 2026-12-13):
     1 animals, **2 size ladder**, 3 tech, **4 side by side**, 5 space, **6 head to head**, 7 human body, 8 earth and weather,
     9 physics and chemistry, 10 ancient history, 11 ocean, then back to 1. Put the step's name in `"topic"`.
     - **Topic days** use the 7 story series in their own order: the unexplained, what if tomorrow, hidden in plain sight, the future files, science or fiction,
       the discovery file, your brain is amazing, then round again (the first round starts at what if tomorrow). Format days don't use up a story series.
     - **Format days** (2, 4, 6): `"topic"` and `"series"` are both the format's name, and the subject can be anything that suits it. Vary the subject from round to round.
     - **Priority subjects** (user, 2026-12-15; series reel only, not the trend reel): **AI, space exploration, medical breakthroughs and future tech**.
       On every step, pick a subject from these when one fits the step (tech → AI or future tech; space → a mission or probe; human body → a medical
       breakthrough; format days → rockets, probes, robots, chips, treatments…), and fall back to the step's usual range only when none fits.
       Skip any subject already in `news.py history`. Fact rules still apply: proven milestones (a first transplant, an approved therapy, a mission's
       result), never hype; for what isn't here yet, use `the future files` and keep today apart from what may come.
     - Put `"rotation": true`, `"topic"` and `"series"` in script.json. To see what's next:
       `python3 -c "import sys; sys.path.insert(0,'scripts'); import build; from common import registry as r; print(build.next_topic(r()), '|', build.next_series(r()))"`.
       build.py refuses the wrong one. Nothing is skipped after a missed day. If the trend reel's best fit is the same series, the trend reel takes its second-best one.
     The trend reel isn't part of the loop: it follows the trend, but shouldn't have the same subject as the day's series reel if another good trend exists.
  A reel may share a topic with a post, but must tell a different fact about it.

Facts (posts and reels) share one numbering: read the highest `number` in `registry.jsonl` and count on from there.
Spread the normal facts over different fields (tech, physics, chemistry, biology, the human body, space, Earth, animals, history of science).

## The routine
1. **Find the trends, right now.** In Chrome open `https://trends.google.com/trending?geo=US` and use the page's own filters.
   Read three things for every topic: **search volume, direction (up or down) and start time** (user, 2026-12-05).
   1. **USA**: past 4 hours, then past 24 hours. Always read both lists, so a huge trend from this morning isn't missed.
   2. Only if that gives no usable trend for the image post: **UK** (`geo=GB`), then **Australia** (`geo=AU`), then **Canada** (`geo=CA`), each past 4 hours,
      then past 24 hours. Stop as soon as you have enough.

   **Biggest volume first**: take 500K+ topics, then 100K+, then the next biggest down to **10K+**. Under 10K isn't usable.
   Between equal volumes, the newer one wins. Keep the best one for the image post.

   A topic is **usable** only if all of these are true:
   - **Going up now**: status is active and the end of the small graph is still climbing. Flat, falling or ended = skip, however big the volume.
   - **Fits the page**: science, space, technology, health, biology, animals, nature, weather and climate science, archaeology, history.
     Check the matching category filters (Science, Technology, Health, Pets and Animals, Climate…) and then the full list, since history has no
     category of its own. Skip sport, celebrities, politics, lotteries, share and crypto prices, and plain local forecasts.
   - **Not posted before** (step 2) and **provable** with the news or fact rules below. No rumours, and no private people's tragedies.

   If Chrome isn't available, ask the user to connect it: the backup feed (`python3 scripts/news.py trends`) shows volume but not direction.
   If they can't, show them the feed's suitable topics with volumes and use only those they approve; otherwise T = 0.
   Put the search term in the post's JSON as `"trend": "geminids meteor shower 2026"`; build.py saves it in the registry.
2. `python3 scripts/news.py history` → every fact and story already posted. **Nothing repeats, ever**: no fact with the same core
   claim (even reworded or in another format: a fact post can't come back as a reel), and no news event already covered by another outlet.
   `fetch` drops posted URLs automatically; same-event and same-fact checks are by reading this list.
3. `python3 scripts/news.py fetch` → stories from the last 48 h, newest first (age shown), already-posted URLs removed.
4. **Choose the posts** using the table above: the image post is the trend post if there is one, otherwise a normal one. Normal news: the newest strong stories (surprising,
   visual, real findings or missions), mixed fields. Skip opinion pieces, deals, gift guides, podcasts, listicles, "on this day".
   For a trend's news story, use a fresh article about it from a reliable outlet, even if it isn't in the `fetch` list.
5. News: read the full article (`python3 scripts/news.py article <i>`, or the page itself), then write `posts/news/<YYYY-MM-DD>-<slug>/post.json`.
6. Facts and reels: verify each one first (fact rules below), then write `posts/facts/<date>-fact-<N>-<slug>/post.json` and
   `posts/reels/<date>-fact-<N>-<slug>/script.json`. A trend reel explains the proven science behind the topic; no speculation about breaking news.
   The text post goes in `posts/text/<date>-fact-<N>-<slug>/post.json` (see "Text post").
7. `python3 scripts/build.py` → writes `FLOW_JOBS.md` in every post that needs visuals, plus one combined `inbox/FLOW_BATCH.md`.
8. Flow, as a batch (see below): generate everything, check it in Flow, use "Download project", then run `scripts/flow_import.py`.
9. `python3 scripts/build.py` again → cards, reels (ElevenLabs voice), captions, registry.
10. Look at every card, every reel thumbnail and frames across each reel before you call it ready. Report to the user:
    - a trends table: topic, country, **volume, direction**, start time, and the post or reel made from it. If nothing was usable, say so.
    - a table of all the pieces with their posting times.
    - **a second table: the posting times without the space animation** (user, 2026-12-20), every day, even when the animation is ready. Only the other three
      pieces, in posting order: Sri Lanka time, US East time, the piece, the files to upload. They keep their normal slots; the animation's slot stays empty.

## Own words, always
Every caption, headline and reel line is written in our own words. Sources are read for the facts, never copied: no sentence or
long phrase lifted from an article, press release or Wikipedia. Names, numbers and short historic quotes (in quotation marks) are fine.
build.py rejects any caption that shares 10+ words in a row with a stored source quote. Only the quotes are stored, so for news also
check this by eye against the full article.

## News post.json
```json
{"cat": "biomed|space|science|tech", "url": "<article url>", "headline": "...", "caption": "...", "image_prompt": "...",
 "sources": [{"name": "...", "url": "<the article>", "quote": "exact supporting sentence"}, {"name": "...", "url": "...", "quote": "..."}]}
```
- **Every point must be 100% correct** (user, 2026-12-05): one reliable source is enough (user, 2026-12-06): the article from a reliable outlet, or
  better the original study, agency or company statement. Put a quote for **every claim** in `sources`; build.py refuses news without one.
  Do the "Last check, line by line" from the fact rules.
- **Use only facts from these sources.** Never invent numbers, names, journals or quotes. If the work was in mice, cells or an early trial, say so plainly.
- **headline**: 6–12 words, following "Headlines that stop the scroll" below.
- **caption**: start with a hook line that states the surprising result in plain words (not "A study in X found…"). Then 2–3 short paragraphs,
  110–190 words: who found what and why it matters → how it works, with one everyday analogy → limits and what's next.
  Then the share line and the question (see "Captions people save and share"). **No source link** in the caption (user, 2026-12-06; build.py
  strips any "Source:" line); the url stays in the JSON. No emojis.
  For health stories, add "Talk to your doctor before changing any medicine." where relevant.
- **image_prompt**: one photoreal, cinematic hero subject (a 3D cell, a translucent brain, a rocket, a planet…). build.py adds the framing and the no-text rule.

## Facts must be 100% correct
Every fact (post or reel) must pass all of these. If any check fails, pick a different fact.
- **Established, not new or disputed**: textbook science, or what NASA/ESA, a university, an encyclopedia or a peer-reviewed review states.
  No myths ("we use 10% of our brain"), no "scientists think", no single new study.
- **Verify it in this session**: find the claim in **one reliable source** (user, 2026-12-06: one is enough): NASA/ESA/NOAA and other agencies,
  a university, a museum, a peer-reviewed paper, an encyclopedia like Britannica, or a major outlet. Not blogs, forums, AI pages or content farms.
  If the source hedges, unclear or looks doubtful, check a second one. Put each source's url and the **exact sentence that supports the claim** in `sources`. build.py refuses a fact without them.
- **Every number must match the sources.** If sources disagree, use the rounded common value with "about", or leave the number out.
  Keep units right (mass vs weight, km vs miles, Earth days vs hours).
- **No overclaiming.** The headline and caption say exactly what the sources say: "about", "up to" and "on average" where the sources use them.
- **No repeats**: check `registry.jsonl`.
- **Name the proof** (user, 2026-12-05): every fact post and reel says in plain words who showed it or how: a real experiment, mission, study or
  institution ("NASA's Kepler telescope spotted it", "In 1971, two scientists flew atomic clocks around the world"). In a reel it is one short spoken line
  and is also in the long caption. A name, never a link, and the named proof must be in a source quote. No vague "scientists say" or "studies show".
- **Last check, line by line**: before any Flow or voice work, go through every headline, spoken line and caption sentence and match each claim to a
  source quote. No matching quote = fix it or cut it.

## Fact post.json (image post)
```json
{"kind": "fact", "number": 66, "cat": "chemistry", "headline": "...", "caption": "...", "image_prompt": "...",
 "sources": [{"name": "NASA", "url": "https://...", "quote": "exact supporting sentence"}, {"name": "...", "url": "...", "quote": "..."}]}
```
- **headline**: 6–12 words, following "Headlines that stop the scroll" below.
- **caption** (fact posts and reels' long caption): **160–220 words**, written to pull people in and keep them reading to the end:
  1. First line: the fact in one punchy sentence (no "Unfolded Fact #N" label).
  2. Make it vivid: what you would see or feel ("Hold it for a minute and it starts to sag…").
  3. Explain why it is true in plain words, with one everyday comparison.
  4. Escalate with 1–2 extra "it gets stranger" details: a record, a twist, a bit of history, a real-world use.
     Use turn phrases ("Now the twist:", "Here is the strangest part.", "It gets weirder.") but vary them between posts.
  5. The share line, then the question (see "Captions people save and share").
  Short paragraphs (1–3 sentences), no emojis, no source links (the sources stay in the JSON; build.py strips any label or "Source:" line).
  **Every extra detail is a fact too**: add a source entry with a verbatim quote for each one, and read the page before writing
  (example: an adult heart is "about the size of two hands clasped together", not "a fist"). If a detail can't be quoted, leave it out.

## Space animation (one a day; user, 2026-12-13)
One silent 8 s vertical Flow clip, modelled on four reels the user chose (frame-by-frame notes: `inbox/reference-videos/ANALYSIS.md`). **The user adds the
audio**: no voice, music, effects, captions, title or ending on it. `posts/space/<date>-<slug>/clip.json`:
```json
{"style": "impact", "subject": "Comet Shoemaker-Levy 9 hits Jupiter", "scene": "one line: what happens from first to last second", "ref": "<real picture or NASA visualisation>",
 "prompt": "...", "caption": "<1-2 short sentences>", "hashtags": ["5 tags"], "keywords": ["5 phrases"],
 "sources": [{"name": "...", "url": "...", "quote": "..."}]}
```
| `style` | Modelled on | What it shows |
|---|---|---|
| `cosmic event` | the gold black hole | one glowing object doing something extreme: a star being pulled apart, two neutron stars spiralling together |
| `human scale` | the walker beside the dark | a tiny person or astronaut against something enormous; the camera moves in and up. Clearly a dream image, never shown as real |
| `journey` | the solar system zoom-out | one unbroken move that keeps revealing something bigger: through Saturn's rings, from a moon's surface out to its giant planet |
| `impact` | Jupiter takes the hit | danger in the first frame, a collision, the aftermath |

- **Something must happen.** In the references, the two that build to a payoff had 41K and 51K likes, the two mood pieces 1.3K and 4.6K (a hint, not proof).
  Write the prompt in time: seconds 0–2 the subject and the tension, 2–5 it builds, 5–8 the payoff.
- **From the references**: the subject glowing on black space in the very first frame, one idea, one continuous shot, constant motion, one warm colour
  (gold, orange) against blue or black, high contrast. No text, labels or logos. Make new scenes in this style; never remake those four videos.
- **Correct science** ("Every shot correct" applies). Two of the references got it wrong: copy their feeling, not their physics. Exact orbits, trails and labels
  don't work in Flow, so avoid ideas that depend on them.
- **Never the same one twice**: read the SPACE list in `python3 scripts/news.py history` first. build.py refuses a subject already used, or the same style
  two days running; also check by eye for the same idea in other words, and don't repeat the day's reel topics.
- **Order**: write clip.json only after both reels are built and checked. Get a free still right first and animate it if Flow allows, because there are no credits for a
  second try. Download that one clip straight to `img/b1.mp4` in its folder (no "Download project"), then run build.py → `space.mp4`, `caption.txt`, `keywords.txt`.
- **Posting**: in the slot marked "Space animation". Remind the user to add the audio from Facebook's own library and to turn on the AI label.

## Text post (OFF since 2026-12-13, only when the user turns it on; was one a day)
A plain text post with no picture, made to get people talking in the comments: a science question many people get wrong,
or one with a surprising answer. Example: "Did Einstein win his Nobel Prize for relativity, or for something else?"
```json
{"kind": "text", "number": 130, "text": "Did Einstein win his Nobel Prize for relativity, or for something else?",
 "answer": "Something else. ...", "sources": [{"name": "...", "url": "...", "quote": "exact sentence that proves the answer"}]}
```
- **text**: the question alone, at most 130 characters, so Facebook offers its coloured background (choose one when posting). No hashtags, no emojis.
  It must be answerable and have one clear, sourced right answer. Good kinds: a famous belief that is wrong (fact rules: no myths stated as true),
  "which one…?" between two or three options, a surprising record ("Which animal has the strongest bite?").
- **answer**: 2–4 short sentences in our own words, with the named proof (fact rules apply in full). build.py writes it to `answer.txt`;
  the user posts it as a reply to the post about 3 hours after it goes live, after people have had time to guess.
- It counts as a fact: it takes the next fact number and must not repeat anything in the registry.

## Reel script.json
```json
{"number": 67, "title": "5-8 words", "length": 37, "series": "the unexplained", "hook": "question",
 "beats": [{"text": "spoken line", "media": "video|image", "prompt": "Flow prompt", "sfx": "explosion@explodes"}],
 "caption": "<one-line fact>\n\n<160-220 words, same rules as fact posts>\n\n<question>",
 "caption_short": "<1-2 short sentences, see Post caption>",
 "sources": [{"name": "...", "url": "...", "quote": "..."}, {"name": "...", "url": "...", "quote": "..."}]}
```
- **Length: 30–45 seconds for the finished video, never over 45** (user, 2026-12-13, from the page's Insights). That includes about 4 s for the
  ending, so write **75–95 words in 8–11 beats** (aim for 85, about 37 s). build.py refuses other word counts before the voice is made, and any reel over 45 s.
  Short beats (6–12 words) mean a new picture every 2.5–4 seconds, which holds attention. Extra images are free; still only 2 video beats.
- **Beat 1 is the hook**: 12 words or fewer, using one of the types in "The first 3 seconds" below, and it **carries the claim itself**, with its number or twist ("Lightning is about five times
  hotter than the surface of the Sun."), never a setup ("A passenger says…", "Two storms can look almost the same…"). Insights (2026-12-08):
  most viewers leave by second 4–5, so the first line and the first shot must already deliver the wow. The middle beats follow the series format below.
  The last beat is the payoff: the strongest line, or the series' closing question. **No call to action** ("Follow The Unfolded for more", "like and share")
  in the narration or the on-screen captions (user, 2026-12-02); build.py rejects it.
- Write numbers as words the narrator can say ("four hundred kilometres"). Don't use ElevenLabs tags.
- **Space reels** (planets, stars, the Moon, the universe, space missions): add `"space": true`. They get a soft, slightly whispery voice (Brian);
  every other reel keeps Liam (user, 2026-12-04). build.py adds the `[softly]` tag itself.
  They also get **background music** (user, 2026-12-14) from `space back music/`, 10 dB under the voice (12 was slightly too quiet for the user). build.py picks the track, never the same one twice in a row: a new
  file first, otherwise the one used longest ago; it notes it as `"music"` in the registry. The user adds tracks (Pixabay) to that folder. **No track with a Content ID label** on its Pixabay page (claims can mute a reel); those are kept in `inbox/music-content-id/`, not used. If the folder is empty, the space reel is built without music: say so in the report. With none or only one track, remind the user to add more. Name the track in the report.
- **Standard ending** (every reel, automatic): 3 s after the last line, the shot blurs, "THE UNFOLDED" unfolds from a cluster of
  letters into the wordmark, a gold rule draws out and "DISCOVER SOMETHING EXTRAORDINARY" fades in, with the page's sound logo
  (`assets/outro.wav`, made by `scripts/outro.py`: a whoosh, then a low hit + chime as the letters land). Don't write it into the script.
- **Top of the reel**: the "THE UNFOLDED" wordmark (no fact number), with the page logo above it once `assets/logo.png` exists.

### The 10 reel series (user, 2026-12-04)
Choose the topic first, then the one series that fits it best, and put its name in `"series"`. Both reels of a day use different series (see "Reels: 2 a day" for the trend reel and the series reel), and over
time all ten get used. The series shapes the story; its name isn't shown or spoken.

Tech ideas per series (examples only; verify each fact as usual):
- `the unexplained`: even the people who build large AI models can't fully explain how they reach an answer.
- `what if tomorrow`: what if the internet went down worldwide for a day? What if every GPS satellite stopped?
- `hidden in plain sight`: how a touchscreen feels your finger; the billions of switches in a phone chip.
- `the future files`: robot surgeons, brain-computer implants, quantum computers.
- `science or fiction`: can AI really think? Do robots dream? Does closing apps save your battery?
- `the discovery file`: a new robot, chip or AI result, told as an investigation.
- `your brain is amazing`: phantom phone vibrations; why your brain trusts a confident voice, even from a machine.

| `series` | For | Story order |
|---|---|---|
| `the unexplained` | Real open mysteries and strange phenomena | Intriguing question → 2–3 pieces of evidence → what science can explain and what is still unknown → a question to the viewer |
| `what if tomorrow` | Hypotheticals worked out with real science | A chain of events, never a list: first minute → first hour → first day → long term |
| `hidden in plain sight` | Science inside everyday objects, nature, the body | Show the striking sight first → then reveal the hidden science |
| `the future files` | Developments that could change our future | The discovery today → what it makes possible → what is still hard → what the future might look like |
| `science or fiction` | Myths, movie science, popular beliefs | The claim → "science or fiction?" → the answer → the real science |
| `the discovery file` | Today's science news, told as an investigation | The unexpected finding → how they found it → why it matters → what happens next |
| `your brain is amazing` | Everyday experiences of the mind | An experience almost everyone has had → the science behind it |
| `size ladder` | Real sizes, smallest to largest, drawn to exact scale | Hook → one object per beat, the next bigger one already peeking in → everything together |
| `side by side` | The same test on 3–6 subjects ("you weigh 70 kg: step on five planets") | Hook → one result per beat → the line that sums it up |
| `head to head` | Two rivals, or an experiment's two groups | Hook → one measurement per beat, numbers counting up → who wins, and why |

### The 3 comparison formats (user, 2026-12-13)
**These three, and only these, look like the user's reference videos instead of our usual reels** (user's rule). The look is built into `scripts/graphics.py`; frames of the
references are in `inbox/reference-videos/` (reel2-4, reel2-5, reel2-7; ignore its inside-the-body reels, 1 and 6), our own samples in `inbox/format-preview/`.

| Series | Look (from the reference) |
|---|---|
| `size ladder` | planet sizes: starry nebula backdrop, opens on everything together with the giant filling the frame, dives to the smallest, one camera move up the ladder, thin white capitals ("NEPTUNE / DIAMETER: 49,244 km") |
| `side by side` | solar storm: bold white title, full-width strips with drifting dust, a hot orange wave sweeps one strip at a time and leaves a result tag, yellow closing line |
| `head to head` | sleep study: navy grid, two outlined cards (teal, coral), full figures, rings, dots and numbers counting up |

**Every reel has a voice** (user, 2026-12-14: no more no-voice reels), these three too, with our usual bold captions (3 words at a time, the current word in gold). The wordmark, hook, 75–95 words, sources, ending and thumbnail stay as in every reel.
Don't copy the references' logos or exact scenes. A trend reel may use these formats when one fits best.
```json
size ladder   beats: every beat {"text": "...", "media": "graphic", "step": "start"}, then step 1, 2, 3…, then "all"
  "graphic": {"measure": "height", "float": true, "note": "Sizes to scale, distances are not", "items": [{"name": "Mercury", "value": 4879, "show": "Diameter: 4,879 km", "prompt": "..."}]}   3–8 items, smallest first
side by side  beats: the same steps
  "graphic": {"title": "You weigh 70 kg on Earth. Now step on 6 worlds.", "event": "Stepping on the scales", "payoff": "Same you. 6 different weights.", "note": "simulated",
              "items": [{"name": "Mars", "sub": "weak pull", "show": "27 kg", "prompt": "..."}]}   3–8 items; "show" is the result tag, about 5 words at most
head to head  beats: the hook is a normal video beat, then "graphic" beats with step 1, 2, 3, "all"
  "graphic": {"left": {"name": "Owl", "prompt": "..."}, "right": {"name": "Eagle", "prompt": "..."},
              "rows": [{"label": "Top speed", "left": 64, "right": 160, "unit": "km/h"}, {"label": "...", "left": 100, "right": 70, "unit": "%", "as": "ring", "tag": "-30%"}]}   2–3 rows; "as": number, ring (percent), dots (small counts)
```
- **Size ladder and side by side need no Flow video**: the drawn scene is there from the first frame, so the hook goes over it. Those days the spare is 20 credits more.
- **The numbers drive the picture**, so each one needs a source quote and all must be the same kind (all average or all record, same unit).
- **Size ladder**: `value` is what the picture really spans, by `"measure"`: `height` for planets (with `"float": true`; by width, Saturn's rings would shrink the planet),
  people, towers and trees; `length` for whales and aircraft. The default backdrop is the reference's nebula; give `"bg"` only if space would look absurd.
- **Pictures**: the whole thing, side view, natural proportions (head to head people: standing, full body). They are cut out automatically, so check that none lost a part (tail, mast, dark edge).
- `"note"` says on screen what isn't real ("simulated", "distances not to scale"). Use round, well-known subjects first: the most-liked reference was simply planet sizes.
- Saved video credits stay as the spare.

**Stay true while being dramatic** (the source rules cover every series):
- `the unexplained`: only if a source says it is still unexplained or debated. If it has an accepted explanation, use another series.
- `what if tomorrow`: say "would" or "could", and back each step with a source. No invented timings: if sources don't give one, use a looser step ("soon after").
- `the future files`: keep what exists today clearly apart from what may come.
- `the discovery file`: the significance, not just the announcement; keep "in mice", "early results" and "may".

### The first 3 seconds: the hook (user, 2026-12-13)
Facebook first looks at whether people stop or scroll past, so the opening matters more than anything after it. Pick the type that fits the topic, put its
name in `"hook"`, and never use the same type in two reels in a row (build.py checks the type, the 12 words and the repeat).

| `hook` | What it does | Example of the style |
|---|---|---|
| `warning` | A mistake, a wrong belief or a danger | "You think black holes suck everything in? That's not how they work." |
| `result` | The astonishing result first, the story after | "This tiny animal can survive the vacuum of space. Here's how." |
| `question` | A direct question the viewer needs answered | "Why does your brain invent dreams every single night?" |
| `contradiction` | Two things that can't both be true, but are | "This planet's day is longer than its year." |
| `try it` | Something to do this second | "Try to tickle yourself. Your brain won't let you." |
| `right now` | It is happening to the viewer at this moment | "Right now, trillions of tiny particles are flying through your body." |
| `character` | The subject speaks (rarely: once a week at most) | "I'm a black hole four million times heavier than your Sun." |

- **The surprise lands in the first 8 words** (about 3 seconds). "Here's how" or "Here's why" may follow in the same beat or the next one.
- **Write 5 openings in at least 3 types, then keep the strongest.** Test: would a stranger who doesn't care about science stop scrolling?
- **A question must carry the surprise itself.** Weak: "Do you know how the brain works?" Strong: "Why do you forget a name, but never the face?"
- **Words and picture hit together**: the first shot shows the very thing the hook names, already moving.
- **Never mislead** (user): the hook is a fact like any other, so it needs a source quote, and the reel must answer it. Don't present an unproven idea as true
  ("we live in a simulation"), don't promise an answer nobody has (say it's unknown), no invented danger. No "watch until the end".
- These are styles, not lines to copy: write a new one for every reel.

### Keep people watching (the most important thing)
- **First second**: the most striking picture of the reel, already moving (video beat).
  No greeting, no background. Many people watch without sound, so the opening line must work as text alone.
- **Open a question and hold the answer** until the last third. Around the middle, add a turn ("But there's a problem.", "Then they looked closer.").
- **Each picture shows exactly what is being said**, and looks different from the one before: wide, then close; dark, then bright; people, then scale.
- **End so it loops**: the last line answers or echoes the first, so a replay feels natural.
- **On-screen captions** (automatic): 3 words at a time, white, the spoken word in gold text. Don't restyle them: the user tried a gold box and big
  opening text on 2026-12-04 and went back to this.
- **Post caption: every reel gets two** (user, 2026-12-05), and the user picks one when posting: `caption-long.txt` from `"caption"` (the long story,
  same rules as fact posts) and `caption.txt` from `"caption_short"`: **1–2 short, simple sentences, 30 words at most**, at most one emoji, then the 5 hashtags. People watch the reel; they don't read.
  The line is a thought from the reel's **own science** that stays in the viewer's head and makes them comment, save or share: a "what if", a twist on who
  we are, a link to their own life. Not a summary, not the reel's opening line, and **not a life lesson or love quote** that uses the science as a metaphor.
  - Approved by the user: "Every night before I sleep, the same thought comes back: what if someone out there is wondering about us too?"
  - Also approved as the style (don't reuse the lines themselves):
    "If one asteroid had missed Earth, something with claws might be reading this instead of you."
    "Look at the gold on your finger. It may have been made when two dead stars crashed into each other."
    "Imagine growing up with two shadows. Our single Sun would look like the strange one."
    "If a black hole can erase the past, did it ever really happen?"
  - Any fact in it needs a source quote; say "might" where it's a what-if. Never ask for a share, save, tag or comment (Facebook shows such posts less).

### Narration style (the user's own instructions: follow them in every reel, trend or not)
Like a storyteller talking to one curious friend: conversational, clear, cinematic, emotionally engaging, for a general audience.
- Short sentences with impact. Each one makes the viewer want the next; hold the answer back until it has been earned.
- No jargon. If a technical word is needed, explain it in the same breath ("tardigrades, animals smaller than a grain of sand").
- Every beat adds something new; never repeat information. Read it aloud before saving: cut anything a person wouldn't say.
- **It must sound like a person wrote it** (user, 2026-12-14; captions and posts too). Before saving, read the whole script once only for this:
  - **Mix the rhythm**: a long, flowing sentence, then a three-word one. A row of equally short sentences sounds like a machine, and so does opening beat after beat with "And", "But", "So" or "Then".
  - **Talk, don't announce**: contractions, "you", plain verbs, and now and then a small honest reaction ("which is a strange thing to find in a shark's eye"). One or two per reel, never in every beat.
  - **One small, concrete, sourced detail** beats any big adjective: the divers were hiding from a storm, not "a remarkable discovery".
  - **Avoid the stock AI phrases**: "Meet the…", "X is the secret", "It's not X, it's Y", "But here's the thing", "Imagine a world", "mind-blowing", "game-changer", "delve", "unlock", neat groups of three, and a tidy moral at the end.
  - **Vary the shape from reel to reel**: not always hook, year, scientists, twist, question. Compare with the last three scripts; if the openings or endings match, rewrite.
  - Human never means loose: no invented personal stories ("when I was a kid"), no made-up quotes or feelings, every fact still sourced.

### Sound effects: a few small ones, on the exact word
**No background music, ambience or drones, except the user's own tracks on space reels** (see "Space reels" above; our synthesised ambience and organ were rejected on 2026-12-04). In every reel, a beat may have one short effect:
`"sfx": "explosion@explodes"` plays on that spoken word; `"sfx": "whoosh"` plays as the beat starts. build.py mixes it under the voice.
- Available: `drop` (water drop), `bubbles`, `wave`, `wind`, `thunder`, `zap` (electricity), `explosion`, `impact` (a reveal), `whoosh` (something moves
  fast), `sparkle` (stars, crystals), `ping` (a signal, sonar), `heartbeat`, `tick` (a clock).
- **2 to 4 per reel**, only where the viewer sees or hears about that very thing. If nothing fits, use none. Never the same effect twice in a reel.

### Reel thumbnail (cover): `"thumbnail"` in script.json → `thumbnail.jpg`
The cover decides whether people tap, so every reel gets one, and **every cover has the same structure** (the user approved the
Moon cover as the model, 2026-12-01). Don't vary the layout; only the words and the picture change.
- A small **kicker** line, then the **giant white title** with its top at 19% of the frame, then a short **sub** line just under it.
  The small lines are widely letter-spaced with a soft shadow, no outline or bar: the **kicker in white**, the **sub line in the
  page's gold** (the same gold as the card headlines), so reels and posts look like one brand.
- The **title is always white** (Anton). thumb.py checks the background behind the text and darkens that band until white reads clearly,
  so a bright sky never swallows the letters.
- The subject is cut out and **covers part of the lower half of the big word**, like the person in front of KENYA in the references.
  thumb.py zooms and shifts the picture (up to 1.7×) so the subject rises into the letters, as far as it can while every letter
  stays at least 60% visible and the top half of the word stays clear. If no subject can be cut out, the word simply sits on the scene.
- No page name or logo on the cover.
```json
"thumbnail": {"kicker": "Every year, our", "title": "MOON", "sub": "drifts 3.8 cm farther away",
              "prompt": "The grey cratered Moon large in a black starry sky, the blue Earth's curved edge rising below it"}
```
- **title**: 1–2 words, the subject itself (MOON, EL NIÑO, LIGHTNING, GPS). Short words print biggest, so 3–8 letters is best.
- **kicker + title + sub read as one sentence** that teases the fact ("Every year, our MOON drifts 3.8 cm farther away").
  Not the reel's first line word for word, and as true as a headline: nothing the reel doesn't back up.
  Use a number or a twist when the fact has one. Kicker 3–6 words, sub 2–6 words.
- **prompt**: a free Flow image made just for the cover (build.py adds the framing: hero subject in the lower part, its top about
  a third of the way down, open space above for the title). Pick a subject Apple Vision can cut out: a person, animal, object or
  planet with a clear edge, not fog, sea or sky. Instead of a prompt, `"image": "img/b3.png"` reuses a beat image.
- Always look at the finished thumbnail.jpg; to redo one: `python3 scripts/thumb.py posts/reels/<dir>`.
- In Business Suite: upload thumbnail.jpg as the reel's cover ("Edit cover" / "Upload image").

### Voice when the API is out of credits
build.py writes `VOICE_SCRIPT.txt` and stops that reel. The user makes the voice on the ElevenLabs website with the voice and model build.py prints
(Liam, Eleven Multilingual v2; space reels: Brian, Eleven v3, stability Natural), with exactly that text (including `[softly]`) and saves it as `voice.mp3` in the reel folder. build.py then times the captions from the audio's pauses
(`scripts/align.py`, tested at about 0.1 s average error against API timings). Never change the script to fit the audio.
- **media**: use `video` for 2 beats (always the hook) and `image` for the rest. Size ladder and side by side need no video, head to head only the hook. Video prompts describe one continuous camera move and the action, with no speech.

### Every shot correct and worth watching (user, 2026-12-05)
- **Real things look like the real thing.** For every real object, animal, place, machine or event in a beat, find real pictures first (NASA, ESA, NOAA,
  museums, the research team's own images) and write the prompt from them: shape, colours, textures, scale, surroundings. Put the page in the beat
  as `"ref": "<url>"`. Wrong: a black hole with a "surface" or a blue ring. Right: NASA's black hole visualisation, a black shadow inside a thin bright ring,
  wrapped in a glowing orange disk that is bent over the top and bottom and brighter on one side.
- **Never photographed** (an exoplanet, a dinosaur's colour): follow the official artist's impression or reconstruction (NASA/ESA, a museum), and don't
  add features the science doesn't support.
- Only uploadable to Flow as a reference if it's public domain or clearly licensed (NASA images usually are); otherwise describe it in the prompt.
- **Ideas that can't be photographed** (information, time) may use a symbolic shot, but it must not show a real object wrongly.
- **Check the result against the ref**: in Flow, compare each image with its real picture and remake it until it matches (images are free).
  For a video beat, get the still right first, then animate that still if Flow allows, so the clip starts correct.
- **Every second worth watching**: one clear, striking subject per shot, strong light and contrast, close or dramatic framing, and the next shot different
  in size or colour. No empty, dull filler shots (an empty room, a plain building). Ask of each shot: would someone stop scrolling for this frame alone?

## Headlines that stop the scroll (cards and reel hooks)
The image headline has one job: make people stop and open the caption. It must be **irresistible and still literally true**:
the caption must deliver exactly what the headline promises.
- **The image text is what most people see, so it matters most** (user, 2026-12-05). Don't state the fact like a textbook; make people *feel* a question.
  Write 5 different versions for every card, then keep the one that would stop a stranger who doesn't care about science.
  - Textbook: "There's a Hole in Your Vision Right Now, and Your Brain Is Painting Over It"
  - Better: "Your Brain Is Hiding [a Hole in Your Vision]. [Here's How to Find It]"
  - Textbook: "Australia's Deadliest Natural Hazard Isn't Fire, Flood or Cyclone. It's Heat"
  - Better: "No Flames. No Fangs. Australia's [Deadliest Natural Hazard] Is [Invisible]"
- **Attribute news**: "Scientists Find…", "New Research Shows…", "Astronomers Just Spotted…", "Doctors Discover…",
  "A New Study Suggests…" (use "suggests" or "may" whenever the source hedges).
- **Use these tricks, and vary them; never open two of the day's headlines the same way:**
  - curiosity gap: "Scientists Found a 'Dragon Ball' Hidden Inside a Deep-Sea Creature"
  - "you" framing: "Your Heart Will Beat About 100,000 Times Before This Time Tomorrow"
  - contrast or surprise: "This Metal Stays Solid on Your Desk but Melts in Your Hand"
  - two-beat reveal: "Octopuses Have Three Hearts, and Their Blood Is Blue"
  - first, biggest or oldest (only if the source says so): "For the First Time, …"
  - a vivid number: "A 7.4 Earthquake Just Shook Alaska…"
  - a twist on a word: "In 1947, a Computer 'Bug' Turned Out to Be a Real Moth"
- **Never**: invent a claim, drop "in mice" or "may" when it matters, add a promise the caption can't keep, or use ALL-CAPS bait words
  (SHOCKING, INSANE) or "You won't believe".
- Wrap 1–2 punch phrases (2–4 words each) in `[brackets]`; these print in gold. Gold goes on the surprise, not on filler words.
- The caption's first line continues the hook in plain words and pays it off right away.

## Captions people save and share (news and fact posts; user, 2026-12-05)
Never write it the common way. If the line could sit on any science page, rewrite it.
- **First line**: pull the reader into the scene or their own body. Facebook cuts the caption early, so this line must make them tap "See more".
  "Close one eye. Part of the world just disappeared, and your brain didn't tell you."
- **One reason to save or share** in every caption: something to try, a date, a safety tip worth keeping, or a fact they'll want to tell someone tonight.
- **Share line** near the end: one short thought from the science that stays in the head, in the same style as the reel captions ("Post caption").
- **Question** (user, 2026-12-08): a **science question about the topic** that people answer from what they know or can look up, so the
  comments become a conversation about the science. Two kinds:
  - what they know: "What's the strangest thing you've learned about black holes, even stranger than this?"
  - a related quiz: "Which black hole is the closest one to Earth?" / "Which planet has the longest day?"
  Not a personal or lifestyle question ("How old will you be in 2042?", "Would you rather…?"), no yes/no question with an obvious answer, no "Did you know?".
  A quiz question's answer needs a source quote in the JSON too, so the user can reply with it.
- Never ask for a share, save, tag or comment. Every line still needs its source.

## Hashtags: exactly 5 per post and reel
Add `"hashtags": ["#A", "#B", "#C", "#D", "#E"]` to every post.json and script.json. build.py appends them as the last line of the caption and refuses anything other than 5 distinct tags.
- Use 2 specific tags (the subject: `#BepiColombo`, `#Narwhal`), 2 field tags (`#MarineBiology`, `#Astronomy`), and 1 broad tag (`#ScienceNews`, `#SpaceFacts`, `#TechNews`).
- Use real, commonly searched tags in CamelCase, with no spaces or punctuation. Never use spammy tags (#viral, #fyp, #explore).
- Don't give two posts on the same day the same set, and don't repeat the same broad tag on every post that day.
- Facebook reads hashtags as topic signals: few and on-topic beat many and loose (Meta warns against hashtag stuffing). Reels carry the
  same 5 in their caption. If the reel follows a trend, one tag is the trend's name as people search it (`#ElNino`, `#SolarEclipse`).

## Keywords: the top 5 per reel (Business Suite's keyword field)
Add `"keywords": [5 phrases]` to every script.json; build.py checks it and writes `keywords.txt`, ready to paste into the reel's keyword field.
Pick the 5 strongest, in this order: (1) the subject (`moon`), (2) the question or phrase people search most (`moon moving away from earth`,
`how hot is lightning`), (3) the fact itself as a search (`moon drifting away`), (4) one closely related term (`tides`),
(5) one broad term (`space facts`). For a trend reel, one of them is the trend exactly as searched (`el nino 2026`).
- Plain lowercase phrases of 1–5 words, no `#`. At most 2 may repeat the hashtags: hashtags label the topic, keywords are what people type.
- **Measure, don't guess** (user, 2026-12-11): run `python3 scripts/news.py keywords "<subject>" "<candidate>" ...`. It lists what people in the US
  type about the subject (Google and YouTube autocomplete) and, for each candidate, how much of it must be typed before autocomplete offers it
  (fewer letters = more searched; "never" = nobody types it). Take each slot's phrase from that list or from candidates that score; prefer
  YouTube hits (video intent). Exact wording matters: "punch the monkey died" shows up, "punch monkey died" never does.
  The 2026-12-11 audit of the 23 reels before then found 7 of 115 keywords nobody types, nearly all slot (3), written from our own fact
  ("spy telescope donated to nasa", "implant gives als patient voice"). A bare one-word subject can drown in other meanings
  ("lightning" brings up Lightning McQueen and the NHL team), so check it really returns the science sense. Vary the broad term
  ("space facts" was on 7 of 23 reels).
- Hashtags stay as they are: 5, at the end of the caption.

## Posting schedule (mainly USA, then Europe; user approved 2026-12-05)
**Audience order (user, 2026-12-03): 1. USA, 2. Europe (UK and the mainland), 3. Canada and Australia.** Canada follows the US times (Toronto = US East).
Schedule everything in **Meta Business Suite**. The user is in Sri Lanka (UTC+5:30). These are winter times: when the US clocks change
(14 March 2027) every US time arrives 1 hour earlier in Sri Lanka, and Europe changes on 28 March 2027; recheck the tables then.
Based on Buffer (14M posts, 2026: Wed/Thu best, Thu 9 am top slot, Sat worst, weekday mornings 7–10 am), Sprout Social (Nov 2025–Feb 2026:
Mon–Thu best, Tue/Wed 12–8 pm, weekends weakest) and Iconosquare (Reels do well on weekend evenings). All in the audience's local time.

**Weekdays (Monday–Friday): 2 reels + 1 image post + 1 space animation**

| Sri Lanka | US East | US West | UK | Central Europe | Sydney | Slot |
|---|---|---|---|---|---|---|
| 18:30 | 08:00 | 05:00 | 13:00 | 14:00 | 00:00 | Image post (on **Thu** move it to **19:30** = 9 am US East, the week's top slot) |
| 23:30 | 13:00 | 10:00 | 18:00 | 19:00 | 05:00 | **Reel 1** |
| 02:00 | 15:30 | 12:30 | 20:30 | 21:30 | 07:30 | Space animation (US afternoon, Europe evening, Australia morning) |
| 05:30 | 19:00 | 16:00 | 00:00 | 01:00 | 11:00 | **Reel 2** |

**Saturday**

| Sri Lanka | US East | UK | Sydney | Slot |
|---|---|---|---|---|
| 19:30 | 09:00 | 14:00 | 01:00 | Image post |
| 23:30 | 13:00 | 18:00 | 05:00 | **Reel 1** |
| 02:00 | 15:30 | 20:30 | 07:30 | Space animation |
| 07:30 | 21:00 | 02:00 | 13:00 | **Reel 2** (weekend evening) |

**Sunday**

| Sri Lanka | US East | UK | Sydney | Slot |
|---|---|---|---|---|
| 18:30 | 08:00 | 13:00 | 00:00 | Image post |
| 20:30 | 10:00 | 15:00 | 02:00 | **Reel 1** (Sunday's top slot) |
| 23:30 | 13:00 | 18:00 | 05:00 | Space animation |
| 05:30 | 19:00 | 00:00 | 11:00 | **Reel 2** (Sunday evening) |

- **A trend image post takes the next open slot once it's ready** (a trend loses value every hour).
- **Spacing** (checked 2026-12-08): no reliable source shows that a new post or reel cuts the reach of one posted a few hours earlier.
  Meta gives no such rule, and the "post lifetime" studies date from 2012. Our own data points the other way: on 2026-12-04 the lightning reel
  was pushed to thousands of people 15 hours after it went live, in the same hours as a newer reel. Reels reach non-followers through
  recommendations; image and text posts reach mainly followers. Still keep at least 2 hours between any two pieces and about 6 between the two reels.
- Reel 1 is the trend reel when it's ready in time, otherwise the series reel.
- Slots after midnight Sri Lanka time are dated the **next** calendar day in Business Suite.
- Write for both audiences: give temperatures, distances and weights in US and metric units.
- Reply to comments in the first hour after a post goes live (the user's part); early replies help it spread.
- These times are other pages' averages. After 2–3 weeks, move the slots to match Insights.
  Each daily report lists all the pieces in posting order with their slot.

## Real images first, Flow second
For every news card, fact card and reel still, first look for a **real, reusable image**. Only if there isn't a good one, use Flow.
**When in doubt, use Flow.** A real image is used only when ALL of these are clearly true; one doubt is enough to choose Flow:
1. You opened the image's own page (not just the article) and it states Public domain, CC0, CC BY or CC BY-SA in plain words.
2. The credit names the agency or the CC author: no Getty, AP, Reuters, AFP, Shutterstock, "courtesy of", or a private photographer on a NASA/NOAA page.
3. It has no logos (NASA meatball or worm, ESA logo, company marks), no watermark, and no text or labels in the picture.
4. No recognisable private person; a public figure only if the story is about them.
5. The picture really shows the subject of the post (not a look-alike or an unrelated file photo).
6. It is at least 900 px on the short side and sharp.
- **Allowed sources** (enforced by the script): NASA, NOAA, USGS, NIH, CDC, NPS (public domain); ESA, ESO, STScI, NOIRLab and Wikimedia Commons,
  **only** when the image's own page states Public domain, CC0, CC BY or CC BY-SA. Read the license on the image page, not the article.
  Never use NC (non-commercial) or ND (no-derivatives) images, news-agency or stock photos, or university press photos unless they carry one of the licenses above.
- **Editing does not make a copyrighted image free to use.** The license is what matters; the grade is only for the page's look.
- **Good real images**: mission photos (spacecraft, planets, launches), telescope images, USGS and NOAA earth and weather photos,
  Wikimedia photos of animals and elements. Bad: diagrams, images with text or labels, logos, anything under 900 px.
- **How**: `python3 scripts/fetch_image.py <image url> posts/<type>/<dir>/img/hero.png --credit "NASA/JPL-Caltech" --license "Public domain"`
  (for reels use `img/bN.png`). It downloads the image, grades it (brightness, contrast, saturation, sharpness), saves it, and records the credit.
  build.py then adds "Image: <credit> (<license>), edited" to the caption, and no Flow job is created for that file.
- For Wikimedia, use a 1280px thumbnail URL (`.../thumb/.../1280px-<name>`), because full-size originals get rate-limited.
- Images of real people: only when the story is about them and the license allows it. Otherwise use a Flow image.

## Flow
Visuals that are not real images (see above) come from Google Flow (labs.google/fx/tools/flow), in the project "The Unfolded".
**Budget: 50 credits a day.** Images are free; a video clip (Veo 3.1 Lite, 8 s) costs 10. The daily plan is 2 reels × 2 clips = 40 credits, which leaves 10. **Order (user, 2026-12-13)**: make and check the 4 reel clips first. If one is bad, the 10 remake it and there is no space animation that day; if all are good, the 10 go to the daily space animation. Never go over 50. Each `FLOW_JOBS.md` lists the target path, whether it's an IMAGE or VIDEO, the aspect ratio and the prompt.
- **Batch method (default, fastest)**: `inbox/FLOW_BATCH.md` has one paste-ready message per group (3:4 images, 9:16 images,
  9:16 videos), with numbered prompts.
  1. In Flow, create a **new project for the day**, named "The Unfolded YYYY-MM-DD". "Download project" exports every file a project has ever held,
     and old files break the auto-pairing. Paste each group as ONE message, and wait until everything has rendered.
  2. Check every result in Flow itself, without downloading: does it match its prompt, does it have no text, letters or watermarks, and are the hands and anatomy right?
     Regenerate only the bad ones, and delete rejected or extra versions so the project holds one good file per job.
  3. Use Flow's **"Download project"** once. Then run `python3 scripts/flow_import.py ~/Downloads/<export>.zip`.
  4. Look at `inbox/flow_sheet.png`: each tile shows a job number with its prompt and the file paired to it. If a pair is wrong,
     swap the `"file"` values in `inbox/flow_map.json`. Then run `python3 scripts/flow_import.py --apply`, then `python3 scripts/build.py`.
  5. Delete the export zip from ~/Downloads.
- **With Claude in Chrome tools** (a session started with `claude --chrome`), do the batch method in a new tab. Generate each video once
  (Veo Lite / Fast). If Flow asks to buy credits or shows an error, stop and ask the user.
- **Without them**: send the jobs to a Chrome-connected session if one is running, or give the user the list of `FLOW_JOBS.md` files.

## Rules
- Keys live only in `.env` (git-ignored, chmod 600). They are sent in headers, never printed and never committed.
- Never post to Facebook or touch the page; the user posts.
- `registry.jsonl` is the record of what has been posted; build.py appends to it. Don't edit old entries.

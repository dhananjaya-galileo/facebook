# Finish posts whose text Claude has written. Run with no args to build every unfinished post in posts/.
#   news post : posts/<dir>/post.json   {"headline", "caption", "url", "cat", "image_prompt"}          -> card.png + caption.txt
#   fact post : posts/<dir>/post.json   {"kind": "fact", "number", "headline", "caption", "image_prompt", "sources"} -> same card
#   text post : posts/text/<dir>/post.json {"kind": "text", "number", "text" (<=130 chars), "answer", "sources"} -> caption.txt + answer.txt
#   fact reel : posts/<dir>/script.json {"number", "title", "caption", "sources", "beats": [{"text", "media": "video"|"image", "prompt"}]}
#                                                                                                   -> voice + reel.mp4 + thumbnail.jpg + caption.txt + keywords.txt
#   space clip: posts/space/<dir>/clip.json {"style", "subject", "scene", "prompt", "caption", "hashtags", "keywords", "sources"} -> space.mp4 (silent) + caption.txt
# Visuals come from Google Flow. If any are missing, the post's FLOW_JOBS.md lists them (file name, aspect, prompt) and the
# post is skipped; save the Flow downloads to those paths and run again. Finished posts are added to registry.jsonl once.
# All missing jobs of the run are also gathered in inbox/FLOW_BATCH.md (one paste-ready Flow message per kind + aspect)
# and inbox/flow_batch.json, which scripts/flow_import.py uses to place a whole "Download project" zip in one go.
# Posts live in posts/news/, posts/facts/ (fact image posts), posts/text/ and posts/reels/.
# Usage: python3 scripts/build.py [posts/<type>/<dir> ...]   (--redo <dir>: remake a finished post in place)
import glob, json, os, re, subprocess, sys
from common import ROOT, register, registry
from functools import partial
import card, graphics, reel, sound, thumb

# ElevenLabs voices (free premade): id, model, tag put before the text, name for the website
VOICE = ("TX3LPaxmHKxFdv7VOQHJ", "eleven_multilingual_v2", "", "Liam, Eleven Multilingual v2")
MUSIC = os.path.join(ROOT, "space back music")  # the user's tracks (Pixabay) for "space": true reels
SPACE_VOICE = ("nPczCjzI2devNBz1zQrb", "eleven_v3", "[softly] ", "Brian, Eleven v3, stability Natural")  # "space": true reels: soft, a little whispery
BATCH = []  # every missing job of this run: (path, kind, aspect, full prompt)
FLOW_STYLE = ("Photoreal, cinematic, dramatic lighting, rich detail, shallow depth of field. "
              "No text, letters, numbers, logos, watermarks or subtitles anywhere.")

def media_path(d, i, b):
    return os.path.join(d, "img", f"b{i + 1}." + ("mp4" if b["media"] == "video" else "png"))

def missing_jobs(d, jobs):
    """jobs = [(path, kind, aspect, prompt)]; write FLOW_JOBS.md for the missing ones and return them."""
    todo = [j for j in jobs if not os.path.exists(j[0])]
    out = os.path.join(d, "FLOW_JOBS.md")
    if todo:
        os.makedirs(os.path.join(d, "img"), exist_ok=True)
        open(out, "w").write(f"# Flow jobs for {os.path.basename(d)}\nSave each download to the exact path, then run `python3 scripts/build.py`.\n\n" +
                             "\n".join(f"## {os.path.relpath(p, ROOT)}\n{kind}, {aspect}\n```\n{prompt} {FLOW_STYLE}\n```\n" for p, kind, aspect, prompt in todo))
    elif os.path.exists(out): os.remove(out)
    BATCH.extend((p, kind, aspect, f"{prompt} {FLOW_STYLE}") for p, kind, aspect, prompt in todo)
    return todo

def write_batch():
    """One Flow chat message per (kind, aspect) group, prompts numbered in job order."""
    groups = {}
    for p, kind, aspect, prompt in BATCH:
        groups.setdefault((kind.split()[0], aspect), []).append((p, prompt))
    jobs, md, n = [], ["# Flow batch\nPaste each block into Flow as ONE message. Check the results in Flow, then use "
                       "\"Download project\" and run `python3 scripts/flow_import.py <zip>`.\n"], 0
    for (kind, aspect), items in groups.items():
        word = "videos (8 s, no speech)" if kind == "VIDEO" else "images"
        lines = []
        for p, prompt in items:
            n += 1
            jobs.append({"job": n, "kind": kind.lower(), "aspect": aspect, "path": os.path.relpath(p, ROOT), "prompt": prompt})
            lines.append(f"{n}. {prompt}")
        md.append(f"## {len(items)} {word}, {aspect}\n```\nGenerate {len(items)} separate {word}, {aspect}, one for each numbered "
                  f"prompt below, in this order. Use each prompt exactly as written and do not combine them.\n\n" + "\n\n".join(lines) + "\n```\n")
    os.makedirs(os.path.join(ROOT, "inbox"), exist_ok=True)
    open(os.path.join(ROOT, "inbox", "FLOW_BATCH.md"), "w").write("\n".join(md))
    json.dump(jobs, open(os.path.join(ROOT, "inbox", "flow_batch.json"), "w"), indent=1, ensure_ascii=False)

def hashtags(d, p):
    """Every post ends with exactly 5 distinct hashtags (letters, digits, underscore)."""
    h = p.get("hashtags", [])
    if len(h) != 5 or len({x.lower() for x in h}) != 5 or not all(re.fullmatch(r"#[A-Za-z][A-Za-z0-9_]*", x) for x in h):
        sys.exit(f"{d}: needs exactly 5 distinct hashtags like \"#SpaceNews\"")
    return " ".join(h)

def keywords(d, p):
    """Search keywords for Business Suite's keyword field: the top 5 plain phrases, no '#', not just the hashtags again."""
    k = [x.strip().lower() for x in p.get("keywords", [])]
    tags = {h.lstrip("#").lower() for h in p.get("hashtags", [])}
    if not len(set(k)) == len(k) == 5 or any(not x or "#" in x or len(x.split()) > 5 for x in k):
        sys.exit(f"{d}: needs exactly 5 distinct \"keywords\" (plain search phrases of 1-5 words, no #)")
    if sum(x.replace(" ", "") in tags for x in k) > 2: sys.exit(f"{d}: keywords mostly repeat the hashtags; use search phrases people type")
    open(os.path.join(d, "keywords.txt"), "w").write(", ".join(k) + "\n")

def credits(p):
    """Caption line for real (non-Flow) images fetched with scripts/fetch_image.py."""
    c = p.get("image_credits", [])
    return "\n\nImage: " + "; ".join(dict.fromkeys(f"{x['credit']} ({x['license']}), edited" for x in c)) if c else ""

def fact_caption(text):
    """Captions carry no "Unfolded Fact #N:" label and no source links (news too, user 2026-12-06) (sources stay in the JSON for checking)."""
    text = re.sub(r"^\s*Unfolded Fact #\d+:\s*", "", text.strip(), flags=re.I)
    text = "\n".join(l for l in text.splitlines() if not l.strip().lower().startswith("source:")).strip()
    return text[:1].upper() + text[1:]

assert fact_caption("Unfolded Fact #66: gallium melts.\n\nWhy?\n\nSource: X https://x") == "Gallium melts.\n\nWhy?"

def words(t): return re.findall(r"[a-z0-9]+", t.lower())

def check_own_words(d, s, limit=10):
    """Captions are written in our own words: no run of `limit`+ words copied from a source quote (names and numbers stay shorter)."""
    cap = " " + " ".join(words(s["caption"])) + " "
    for q in (x.get("quote", "") for x in s.get("sources", [])):
        q = words(q)
        for i in range(len(q) - limit + 1):
            if " " + " ".join(q[i:i + limit]) + " " in cap:
                sys.exit(f"{d}: caption copies the source word for word (\"{' '.join(q[i:i + limit])}…\"); rewrite it in your own words")

def check_sources(d, s):
    """Facts and news must be backed by a reliable source (one is enough, user 2026-12-06), with the quote that supports each claim."""
    if not any(x.get("url") and x.get("quote") for x in s.get("sources", [])):
        sys.exit(f"{d}: every post needs a source with a supporting quote")
    check_own_words(d, s)

def build_text(d, p):
    """Daily text post (user 2026-12-08): a question short enough for Facebook's coloured background, plus a sourced answer the user replies with."""
    if not p.get("text") or len(p["text"]) > 130 or "#" in p["text"]: sys.exit(f"{d}: \"text\" must be a question of at most 130 characters, no hashtags")
    if not p.get("answer"): sys.exit(f"{d}: needs an \"answer\" (posted later as a reply)")
    check_sources(d, {**p, "caption": p["text"] + " " + p["answer"]})
    open(os.path.join(d, "caption.txt"), "w").write(p["text"].strip() + "\n")
    open(os.path.join(d, "answer.txt"), "w").write(fact_caption(p["answer"]) + "\n")
    return {"kind": "fact", "format": "text", "number": p["number"], "title": p["text"]}

def build_news(d):
    p = json.load(open(os.path.join(d, "post.json")))
    if p.get("kind") == "text": return build_text(d, p)
    fact = p.get("kind") == "fact"
    check_sources(d, p)
    tags = hashtags(d, p)
    hero = os.path.join(d, "img", "hero.png")
    framing = "One hero subject centered in the upper 60% of the frame, dark or softly blurred background; the bottom 40% is dark and empty."
    if missing_jobs(d, [(hero, "IMAGE", "portrait 3:4", f"{p['image_prompt']} {framing}")]): return False
    card.render(hero, p["headline"], os.path.join(d, "card.png"))
    open(os.path.join(d, "caption.txt"), "w").write(fact_caption(p["caption"]) + credits(p) + "\n\n" + tags + "\n")
    if fact: return {"kind": "fact", "format": "post", "number": p["number"], "title": p["headline"]}
    return {"kind": "news", "cat": p.get("cat"), "title": p["headline"], "url": p["url"]}

STORIES = ("the unexplained", "what if tomorrow", "hidden in plain sight", "the future files", "science or fiction", "the discovery file", "your brain is amazing")
FORMATS = ("size ladder", "side by side", "head to head")  # from the user's reference reels
SERIES = STORIES + FORMATS

HOOKS = ("warning", "result", "question", "contradiction", "try it", "right now", "character")

MAX_REEL = 45  # seconds, ending included (the page's Insights: 30-45 s works best; user 2026-12-13)

def length_error(n_words):
    """Checked before the voice is made: at the slowest pace measured (2.3 words/s) 95 words + the 3.9 s ending is about 45 s."""
    if not 75 <= n_words <= 95: return f"the script has {n_words} words; a 30-45 s reel needs 75 to 95"

assert length_error(74) and length_error(96) and not length_error(75) and not length_error(95)

def hook_error(s, entries):
    """The first 3 seconds decide whether people stay (user 2026-12-13): a known hook type, short, and not the last reel's type again."""
    if s.get("hook") not in HOOKS: return f"\"hook\" must be one of: {', '.join(HOOKS)}"
    if len(s["beats"][0]["text"].split()) > 12: return "the first beat is the hook: 12 words at most"
    if s["hook"] == next((e.get("hook") for e in reversed(entries) if e.get("format") == "reel"), None): return f"the last reel also opened with a \"{s['hook']}\" hook; use another type"

assert hook_error({"hook": "result", "beats": [{"text": "a b"}]}, [{"format": "reel", "hook": "warning"}, {"format": "post"}]) is None
assert hook_error({"hook": "result", "beats": [{"text": "a b"}]}, [{"format": "reel", "hook": "result"}, {"format": "post"}])
assert hook_error({"hook": "result", "beats": [{"text": "a " * 13}]}, []) and hook_error({"beats": [{"text": "a"}]}, [])

# The series reel's 11-day loop (user 2026-12-13): 8 topic days told in the 7 story series, with the 3 new formats (about anything) at 2, 4 and 6
TOPICS = ("animals", "size ladder", "tech", "side by side", "space", "head to head", "human body",
          "earth and weather", "physics and chemistry", "ancient history", "ocean")

def after(loop, used):
    """The one after the last used, going round."""
    return loop[(loop.index(used[-1]) + 1) % len(loop)] if used else loop[0]

def next_topic(entries): return after(TOPICS, [e["topic"] for e in entries if e.get("rotation") and e.get("topic")])

def next_series(entries):
    topic = next_topic(entries)
    return topic if topic in FORMATS else after(STORIES, [e["series"] for e in entries if e.get("rotation") and e["series"] in STORIES])

def next_music(files, entries):
    """Space reels take turns through the music folder: a new track first, otherwise the one used longest ago (user 2026-12-14)."""
    used = [e.get("music") for e in entries]
    return min(sorted(files), key=lambda f: max((i for i, u in enumerate(used) if u == f), default=-1), default=None)

_m = [{"music": "a"}, {}, {"music": "b"}]
assert next_music(["b", "a"], []) == "a" and next_music(["a", "b"], _m) == "a" and next_music(["a", "b"], _m + [{"music": "a"}]) == "b" and next_music(["a", "b", "c"], _m) == "c"

def _days(n, e):
    for _ in range(n): e = e + [{"rotation": True, "topic": next_topic(e), "series": next_series(e)}]
    return [(x["topic"], x["series"]) for x in e[-n:]]
_l = _days(12, [{"rotation": True, "series": "the unexplained"}])
assert _l[0] == ("animals", "what if tomorrow") and _l[2] == ("tech", "hidden in plain sight") and _l[11] == ("animals", "hidden in plain sight")
assert [s for _, s in _l[1:6:2]] == list(FORMATS) and _l[10] == ("ocean", "what if tomorrow")

def finish_reel(d, s, tags):
    """Thumbnail, the two captions and the registry entry."""
    if s.get("thumbnail"): thumb.from_dir(d)
    for name, text in (("caption.txt", s["caption_short"]), ("caption-long.txt", fact_caption(s["caption"]))):  # the user picks one when posting
        open(os.path.join(d, name), "w").write(text.strip() + credits(s) + "\n\n" + tags + "\n")
    return {"kind": "fact", "format": "reel", "hook": s["hook"], "series": s["series"], **({"rotation": True} if s.get("rotation") else {}), **({"topic": s["topic"]} if s.get("topic") else {}), "number": s["number"], "title": s["title"]}

def build_fact(d):
    s = json.load(open(os.path.join(d, "script.json")))
    hist = [e for e in registry() if os.path.basename(e.get("dir", "")) != os.path.basename(d)]  # a remade reel is checked against the others, not itself
    if s.get("series") not in SERIES: sys.exit(f"{d}: \"series\" must be one of: {', '.join(SERIES)}")
    if err := hook_error(s, hist) or length_error(sum(len(b["text"].split()) for b in s["beats"])): sys.exit(f"{d}: {err}")
    if s.get("rotation") and s.get("topic") != next_topic(hist): sys.exit(f"{d}: today's series reel must have \"topic\": \"{next_topic(hist)}\"")
    if s.get("rotation") and s["series"] != next_series(hist): sys.exit(f"{d}: today's rotation reel must use \"{next_series(hist)}\"")
    if err := graphics.check(s): sys.exit(f"{d}: {err}")
    for b in s["beats"]: sound.event(b, [{"word": w, "start": 0} for w in b["text"].split()])  # a wrong sfx fails before any Flow or voice work
    check_sources(d, s)
    if re.search(r"\b(follow|subscribe|like and share)\b", s["beats"][-1]["text"], re.I):
        sys.exit(f"{d}: no call to action at the end of the reel (no 'Follow The Unfolded for more'); end on the fact")
    if not 0 < len(s.get("caption_short", "").split()) <= 30: sys.exit(f"{d}: needs \"caption_short\", 1-2 sentences of 30 words at most")
    track = None
    if s.get("space"):
        track = next_music([f for f in os.listdir(MUSIC) if f.lower().endswith((".mp3", ".wav", ".m4a"))] if os.path.isdir(MUSIC) else [], hist)
        if not track: print(f"NO MUSIC {os.path.relpath(d, ROOT)}: there is no track in {MUSIC}, so this space reel gets none")
    tags = hashtags(d, s)
    keywords(d, s)  # checked up front, so a bad list fails before any Flow or voice work
    paths = [None if b["media"] == "graphic" else media_path(d, i, b) for i, b in enumerate(s["beats"])]
    jobs = [(p, "VIDEO (8 s, no speech)" if b["media"] == "video" else "IMAGE", "portrait 9:16", b["prompt"]) for p, b in zip(paths, s["beats"]) if p]
    jobs += [(p, "IMAGE", "portrait 3:4", prompt) for p, prompt in graphics.jobs(s, d)]
    t = s.get("thumbnail")
    if t and "prompt" in t:  # the reel cover gets its own (free) Flow image, composed for the layered title
        jobs.append((os.path.join(d, t.get("image", "img/thumb.png")), "IMAGE", "portrait 9:16", t["prompt"] + " " + thumb.FRAMING))
    if missing_jobs(d, jobs): return False
    if None in paths:
        scene, prev = graphics.Scene(s, d), 0
        for i, b in enumerate(s["beats"]):
            if b["media"] == "graphic": paths[i] = partial(graphics.Shot, scene, prev, b["step"]); prev = b["step"]
    vp = os.path.join(d, "voice")
    voice, model, tag, name = SPACE_VOICE if s.get("space") else VOICE
    text = tag + " ".join(b["text"] for b in s["beats"])
    if not os.path.exists(vp + ".words.json"):
        if os.path.exists(vp + ".mp3"):  # a voice made by hand on the ElevenLabs website: time the words from its pauses
            subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "align.py"), vp + ".mp3", os.path.join(d, "script.json"), vp + ".words.json"], check=True)
        elif subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "eleven_tts.py"), "-", vp, "--voice", voice, "--model", model], input=text, text=True).returncode:
            open(os.path.join(d, "VOICE_SCRIPT.txt"), "w").write(text + "\n")
            print(f"NEEDS VOICE {os.path.relpath(d, ROOT)}: the API failed; make VOICE_SCRIPT.txt on the ElevenLabs website "
                  f"({name}), save it as voice.mp3 in that folder, and run build.py again")
            return False
    words = json.load(open(vp + ".words.json"))
    counts = [len(b["text"].split()) for b in s["beats"]]
    if sum(counts) != len(words): sys.exit(f"{d}: word count mismatch, script {sum(counts)} vs voice {len(words)}; delete voice.* and rerun")
    total = words[-1]["end"] + 0.9 + reel.outro.DUR  # as reel.render makes it
    if total > MAX_REEL: sys.exit(f"{d}: the reel would be {total:.1f} s, over {MAX_REEL}; cut a line, delete voice.* and rerun")
    starts, sfx, i = [], [], 0
    for b, c in zip(s["beats"], counts):
        starts.append(0.0 if i == 0 else words[i]["start"] - 0.15); sfx.append(sound.event(b, words[i:i + c])); i += c
    reel.render(paths, starts, words, vp + ".mp3", os.path.join(d, "reel.mp4"), [e for e in sfx if e], os.path.join(MUSIC, track) if track else None)
    return {**finish_reel(d, s, tags), **({"music": track} if track else {})}

SPACE_STYLES = ("cosmic event", "human scale", "journey", "impact")

def space_error(p, entries):
    """Daily space animation (user 2026-12-13): no subject ever twice, and not yesterday's style again."""
    old = [e for e in entries if e.get("kind") == "space"]
    if p.get("style") not in SPACE_STYLES: return f"\"style\" must be one of: {', '.join(SPACE_STYLES)}"
    if not p.get("subject") or not p.get("scene"): return "needs \"subject\" and \"scene\""
    if words(p["subject"]) in [words(e["subject"]) for e in old]: return f"\"{p['subject']}\" was already animated; pick another subject"
    if old and old[-1]["style"] == p["style"]: return f"the last animation was also \"{p['style']}\"; use another style"

_a = {"style": "impact", "subject": "Comet hits Jupiter", "scene": "x"}
assert space_error(_a, []) is None and space_error(_a, [{"kind": "space", "subject": "comet hits jupiter", "style": "journey"}])
assert space_error(_a, [{"kind": "space", "subject": "Saturn", "style": "impact"}]) and space_error({**_a, "style": "?"}, [])

def build_space(d):
    p = json.load(open(os.path.join(d, "clip.json")))
    if err := space_error(p, registry()): sys.exit(f"{d}: {err}")
    if not 0 < len(p.get("caption", "").split()) <= 30: sys.exit(f"{d}: \"caption\" is 1-2 sentences of 30 words at most")
    check_sources(d, p)
    tags = hashtags(d, p); keywords(d, p)
    src = os.path.join(d, "img", "b1.mp4")
    if missing_jobs(d, [(src, "VIDEO (8 s, no speech)", "portrait 9:16", p["prompt"])]): return False
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920",
                    "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", os.path.join(d, "space.mp4")], check=True)  # silent: the user adds the audio
    open(os.path.join(d, "caption.txt"), "w").write(fact_caption(p["caption"]) + "\n\n" + tags + "\n")
    return {"kind": "space", "style": p["style"], "subject": p["subject"], "title": f"[{p['style']}] {p['subject']}: {p['scene']}"}

def main():
    redo = "--redo" in sys.argv  # remake an already registered post in place (its registry entry stays as it is)
    if redo: sys.argv.remove("--redo")
    dirs = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "posts", "*", "*")))
    done = {os.path.basename(e["dir"]) for e in registry()}  # older entries predate the news/facts/reels folders
    waiting = 0
    for d in map(os.path.abspath, dirs):
        rel = os.path.relpath(d, ROOT)
        if os.path.basename(d) in done and not redo: continue
        name = next((n for n in ("post.json", "script.json", "clip.json") if os.path.exists(os.path.join(d, n))), None)
        if not name: continue
        if name == "clip.json" and waiting: print("WAITS   ", rel, "(finish the reels first: the animation only gets the spare credits)"); continue
        entry = {"post.json": build_news, "script.json": build_fact, "clip.json": build_space}[name](d)
        if entry:
            trend = json.load(open(os.path.join(d, name))).get("trend")  # the search it was made for, if any
            if os.path.basename(d) not in done: register({**entry, **({"trend": trend} if trend else {}), "dir": rel})
            print("READY  ", rel)
        else:
            waiting += 1; print("NEEDS FLOW", os.path.join(rel, "FLOW_JOBS.md"))
    if waiting:
        write_batch()
        print(f"\n{waiting} post(s) wait for {len(BATCH)} Flow visuals: inbox/FLOW_BATCH.md has them as paste-ready batches.")

if __name__ == "__main__":
    main()

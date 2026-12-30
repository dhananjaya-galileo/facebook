# Build every reel whose text Claude has written (or only the folders given).
#   posts/reels/<dir>/script.json -> voice + reel.mp4 + caption.txt + caption-long.txt + keywords.txt
# Missing Flow pictures: the folder's FLOW_JOBS.md lists them, and inbox/FLOW_BATCH.md + flow_batch.json gather all of them for
# scripts/flow_import.py. Run again when they are in place. Finished ones are added to registry.jsonl once.
# Usage: python3 scripts/build.py [posts/reels/<dir> ...]
import glob, json, os, re, subprocess, sys
from common import ROOT, register, registry
from functools import partial
import graphics, reel, thumb

# This page's own ElevenLabs voices, taking turns: name -> (id, model). Both are calm American women who explain; never The Unfolded's Liam or Brian (user 2026-12-14)
VOICES = {"Matilda": ("XrExE9yKIg1WjnnlVkGX", "eleven_multilingual_v2"), "Bella": ("hpp4J3VqNfWAUOO0d1Us", "eleven_multilingual_v2")}
BATCH = []  # every missing job of this run: (path, kind, aspect, full prompt)
FLOW_STYLE = ("Hyper-realistic 3D macro cutaway filling the whole frame edge to edge, seen from very close, true to the real structure, natural glistening textures, fine detail, soft cinematic light, shallow depth of field, clean and not gory. "
              "No text, letters, numbers, labels, logos or watermarks anywhere.")

def media_path(d, i, b):
    return os.path.join(d, "img", f"b{i + 1}." + ("mp4" if b["media"] == "video" else "png"))

def media_paths(d, beats):
    """The file of every beat; "same" = the clip of the beat before runs on; None for a drawn graphic."""
    out = []
    for i, b in enumerate(beats):
        if b["media"] == "same" and not (out and out[-1] and out[-1].endswith(".mp4")): sys.exit(f"{d}: beat {i + 1} is \"same\", but the beat before it is not a video")
        out.append(None if b["media"] == "graphic" else out[-1] if b["media"] == "same" else media_path(d, i, b))
    return out

assert [p and p[-6:] for p in media_paths("d", [{"media": m} for m in ("video", "same", "image", "graphic")])] == ["b1.mp4", "b1.mp4", "b3.png", None]

def missing_jobs(d, jobs, style=FLOW_STYLE):
    """jobs = [(path, kind, aspect, prompt)]; write FLOW_JOBS.md for the missing ones and return them."""
    todo = [j for j in jobs if not os.path.exists(j[0])]
    out = os.path.join(d, "FLOW_JOBS.md")
    if todo:
        os.makedirs(os.path.join(d, "img"), exist_ok=True)
        open(out, "w").write(f"# Flow jobs for {os.path.basename(d)}\nSave each download to the exact path, then run `python3 scripts/build.py`.\n\n" +
                             "\n".join(f"## {os.path.relpath(p, ROOT)}\n{kind}, {aspect}\n```\n{prompt} {style}\n```\n" for p, kind, aspect, prompt in todo))
    elif os.path.exists(out): os.remove(out)
    BATCH.extend((p, kind, aspect, f"{prompt} {style}") for p, kind, aspect, prompt in todo)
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
        sys.exit(f"{d}: needs exactly 5 distinct hashtags like \"#HumanBody\"")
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
    return "\n\nImage: " + "; ".join(f"{x['credit']} ({x['license']}), edited" for x in c) if c else ""

def clean_caption(text):
    """No source links in captions; the sources stay in the JSON."""
    return "\n".join(l for l in text.strip().splitlines() if not l.strip().lower().startswith("source:")).strip()

assert clean_caption("A bump.\n\nWhy?\n\nSource: X https://x") == "A bump.\n\nWhy?"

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
    """Everything must be backed by a reliable source, with the quote that supports each claim."""
    if not any(x.get("url") and x.get("quote") for x in s.get("sources", [])):
        sys.exit(f"{d}: every reel needs a source with a supporting quote")
    check_own_words(d, s)

SERIES = ("inside view", "head to head")  # the narrated cutaway; the same plus a two-group study panel (scripts/graphics.py)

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

TOPICS = ("human body", "animals", "chemical reactions", "trees and plants", "everyday objects", "food and cooking", "Earth and planets", "tiny life")

def after(loop, used):
    """The one after the last used, going round."""
    return loop[(loop.index(used[-1]) + 1) % len(loop)] if used else loop[0]

def next_topic(entries): return after(TOPICS, [e["topic"] for e in entries if e.get("topic")])

assert next_topic([]) == TOPICS[0] and next_topic([{"topic": TOPICS[-1]}]) == TOPICS[0] and next_topic([{"topic": TOPICS[0]}, {"topic": None}]) == TOPICS[1]

def label(b, spoken):
    """(seconds, TEXT) of a beat's "label": "HEMATOMA@hematoma" (shown from that spoken word), or None."""
    if not b.get("label"): return None
    text, _, word = b["label"].partition("@")
    clean = lambda w: re.sub(r"[^\w]", "", w.lower())
    hit = next((w["start"] for w in spoken if clean(w["word"]) == clean(word)), None)
    if hit is None or not text.strip() or len(text) > 22 or b["media"] == "graphic":
        sys.exit(f"bad label \"{b['label']}\": up to 22 letters, then @ and a word spoken in that beat, on a picture or clip")
    return hit, text.upper()

assert label({"label": "Lump@lump", "media": "image"}, [{"word": "a", "start": 0}, {"word": "lump.", "start": 1.2}]) == (1.2, "LUMP") and label({}, []) is None

def point_ok(pt): return bool(pt) and len(pt) == 2 and all(0 < x < 1 for x in pt)

def finish_reel(d, s, tags):
    """The two captions and the registry entry."""
    for name, text in (("caption.txt", s["caption_short"]), ("caption-long.txt", clean_caption(s["caption"]))):  # the user picks one when posting
        open(os.path.join(d, name), "w").write(text.strip() + credits(s) + "\n\n" + tags + "\n")
    return {"format": "reel", "number": s["number"], "series": s["series"], "topic": s.get("topic"), "hook": s["hook"], "title": s["title"]}

def build_reel(d):
    s = json.load(open(os.path.join(d, "script.json")))
    if s.get("series") not in SERIES: sys.exit(f"{d}: \"series\" must be one of: {', '.join(SERIES)}")
    if err := hook_error(s, registry()) or length_error(sum(len(b["text"].split()) for b in s["beats"])): sys.exit(f"{d}: {err}")
    if not s.get("trend") and s.get("topic") != next_topic(registry()): sys.exit(f"{d}: today's reel must have \"topic\": \"{next_topic(registry())}\" (or a \"trend\")")
    if s.get("trend") and s.get("topic"): sys.exit(f"{d}: a trend reel has no \"topic\"; the loop waits for the next normal reel")
    if err := graphics.check(s): sys.exit(f"{d}: {err}")
    for b in s["beats"]: label(b, [{"word": w, "start": 0} for w in b["text"].split()])  # a wrong label fails before any Flow or voice work
    check_sources(d, s)
    if re.search(r"\b(follow|subscribe|like and share)\b", s["beats"][-1]["text"], re.I):
        sys.exit(f"{d}: no call to action at the end of the reel (no 'Follow for more'); end on the fact")
    if not 0 < len(s.get("caption_short", "").split()) <= 30: sys.exit(f"{d}: needs \"caption_short\", 1-2 sentences of 30 words at most")
    tags = hashtags(d, s)
    keywords(d, s)  # checked up front, so a bad list fails before any Flow or voice work
    paths = media_paths(d, s["beats"])
    jobs = [(p, "VIDEO (8 s, no speech)" if b["media"] == "video" else "IMAGE", "portrait 9:16", b["prompt"]) for p, b in zip(paths, s["beats"]) if p and b["media"] != "same"]
    jobs += [(p, "IMAGE", "portrait 3:4", prompt) for p, prompt in graphics.jobs(s, d)]
    if missing_jobs(d, jobs): return False
    for i, b in enumerate(s["beats"]):
        if b.get("label") and not point_ok(b.get("point")):
            print(f"NEEDS POINT {os.path.relpath(d, ROOT)}: look at {os.path.basename(paths[i])} and add \"point\": [x, y] (0-1 from the left and top) to beat {i + 1}"); return False
    if None in paths:
        scene, prev = graphics.Scene(s, d), 0
        for i, b in enumerate(s["beats"]):
            if b["media"] == "graphic": paths[i] = partial(graphics.Shot, scene, prev, b["step"]); prev = b["step"]
    vp, who = os.path.join(d, "voice"), after(list(VOICES), [e["voice"] for e in registry() if e.get("voice")])
    text = " ".join(b["text"] for b in s["beats"])
    if not os.path.exists(vp + ".words.json"):
        if os.path.exists(vp + ".mp3"):  # a voice made by hand on the ElevenLabs website: time the words from its pauses
            subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "align.py"), vp + ".mp3", os.path.join(d, "script.json"), vp + ".words.json"], check=True)
        elif subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "eleven_tts.py"), "-", vp, "--voice", VOICES[who][0], "--model", VOICES[who][1]], input=text, text=True).returncode:
            open(os.path.join(d, "VOICE_SCRIPT.txt"), "w").write(text + "\n")
            print(f"NEEDS VOICE {os.path.relpath(d, ROOT)}: the API failed; make VOICE_SCRIPT.txt on the ElevenLabs website "
                  f"({who}, Eleven Multilingual v2), save it as voice.mp3 in that folder, and run build.py again")
            return False
    words = json.load(open(vp + ".words.json"))
    counts = [len(b["text"].split()) for b in s["beats"]]
    if sum(counts) != len(words): sys.exit(f"{d}: word count mismatch, script {sum(counts)} vs voice {len(words)}; delete voice.* and rerun")
    total = words[-1]["end"] + 0.9 + reel.outro.DUR  # as reel.render makes it
    if total > MAX_REEL: sys.exit(f"{d}: the reel would be {total:.1f} s, over {MAX_REEL}; cut a line, delete voice.* and rerun")
    starts, labels, i = [], [], 0
    for b, c in zip(s["beats"], counts):
        starts.append(0.0 if i == 0 else words[i]["start"] - 0.15)
        at = label(b, words[i:i + c]); labels.append(at and (*at, b["point"])); i += c
    reel.render(paths, starts, words, vp + ".mp3", os.path.join(d, "reel.mp4"), labels)
    if s.get("thumbnail"): thumb.make(d)
    else: print(f"NO COVER {os.path.relpath(d, ROOT)}: add \"thumbnail\" to script.json and run python3 scripts/thumb.py {os.path.relpath(d, ROOT)}")
    return {**finish_reel(d, s, tags), "voice": who}

def main():
    dirs = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "posts", "reels", "*")))
    done, waiting = {e["dir"] for e in registry()}, 0
    for d in map(os.path.abspath, dirs):
        rel = os.path.relpath(d, ROOT)
        if rel in done or not os.path.exists(os.path.join(d, "script.json")): continue
        entry = build_reel(d)
        if entry:
            trend = json.load(open(os.path.join(d, "script.json"))).get("trend")  # the search it was made for, if any
            register({**entry, **({"trend": trend} if trend else {}), "dir": rel}); print("READY  ", rel)
        else: waiting += 1; print("WAITS  ", rel)
    if BATCH:
        write_batch()
        print(f"\n{waiting} piece(s) wait, {len(BATCH)} Flow visuals missing: inbox/FLOW_BATCH.md has them as paste-ready batches.")

if __name__ == "__main__":
    main()

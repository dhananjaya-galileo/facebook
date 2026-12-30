# Build a photo episode from its plan (episodes/<ep>/plan.py):
#   check   : every line/cue/shot/card in the plan is consistent (runs first, always)
#   jobs    : IMAGE_JOBS.json + IMAGE_PROMPTS.md (sheets first, then shots) for Google Flow
#   voice   : ElevenLabs v3 takes per line (skips lines that already have a take)
#   edit    : lay lines + cards on a timeline, place every shot on its cue word, write src/videos/photo/<ep>.ts,
#             copy finished images into public/<ep>/, synthesise the sound bed
# Usage: python3 scripts/build_episode.py the-world-below/s1e1 check|jobs|voice|edit|subs [...]
# Layout: episodes/<series>/characters/ (sheets), episodes/<series>/<ep>/ (plan.py, images/, voice/).
# Outputs use the episode id (e.g. s1e1): public/<id>/, src/videos/photo/<id>.ts (EP_<ID>), <ID>.en.srt.
# shortcut: ids are not series-prefixed, so two series must not both have an s1e1 rendered at the same time; prefix when a 2nd series starts
import json, os, re, runpy, shutil, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
untag = lambda s: re.sub(r"\[[^\]]*\]", " ", s)

STYLE = ("STYLE: premium flat-colour editorial illustration, modern graphic-novel look, ink-black outlines with variable stroke weight, "
         "flat colours with one soft cel-shadow tone, subtle paper grain, soft drop shadows grounding every character. DARK moody palette: "
         "deep slate-blue and charcoal shadows; the brightest accents are the light sources. 2D illustration, "
         "NOT 3D, NOT photoreal, NOT anime. Landscape 16:9.")
RULES = ("RULES: correct hands with five fingers; each hand holds at most one object, firmly; nothing floats, appears or vanishes; "
         "nobody overlaps or passes through another person, a wall or any object; feet planted on the ground; light comes only from the "
         "light sources described; no readable text, letters, numbers, logos or subtitles anywhere.")
FACES = ("FACES: everyone has simple cartoon faces in the same style as the character sheets: smooth round off-white faces, small dark oval "
         "eyes with a tiny white catchlight, thin eyebrows, simple mouths, no nose detail, no realistic features.")
# the orange cap is the hero's signature: mention it only when he is in the shot, otherwise forbid it (else Flow adds orange caps)
CAP_HERO = "Only the hero wears an orange cap; the brightest accent is his orange cap."
CAP_NONE = "Nobody in this image wears an orange cap or any orange hat."
LOCK = {
 "hero": "THE HERO (exactly as in his reference sheets): orange baseball cap, short messy dark-brown hair, off-white round face with dark oval eyes, navy zip-up work jacket over a grey t-shirt, charcoal cargo trousers, brown boots, black watch with a glowing teal face on his LEFT wrist.",
 "mara": "MARA (exactly as in her reference sheet): grey work cap with a black headlamp, short dark-grey hair, dark teal work jacket with silver reflective stripes, tool belt.",
 "teo": "TEO (exactly as in his reference sheet): eight-year-old boy, messy light-brown hair, yellow jacket over a red-and-white striped t-shirt, jeans, GREEN backpack.",
 "sup": "THE SUPERVISOR (exactly as in his reference sheet): big man, slicked-back black hair, thick black moustache, bright yellow high-vis vest over white shirt and dark tie, keys on his belt.",
}
CAMS = {"push": ([1.03, .5, .5], [1.12, .5, .45]), "pushL": ([1.03, .45, .5], [1.13, .35, .45]), "pushR": ([1.03, .55, .5], [1.13, .65, .45]),
        "pull": ([1.14, .5, .45], [1.02, .5, .5]), "panR": ([1.12, .38, .5], [1.12, .62, .5]), "panL": ([1.12, .62, .5], [1.12, .38, .5]),
        "tiltUp": ([1.12, .5, .66], [1.12, .5, .34]), "tiltDown": ([1.12, .5, .34], [1.12, .5, .66]), "hold": ([1.04, .5, .5], [1.08, .5, .5])}
GLOWS = {"glowRed": "rgba(255,40,30,0.22)", "glowTeal": "rgba(40,220,200,0.18)", "glowWarm": "rgba(255,170,70,0.22)", "glowBlue": "rgba(120,160,255,0.16)"}

def load(ep):
    d = os.path.join(ROOT, "episodes", ep)
    return d, runpy.run_path(os.path.join(d, "plan.py"))

def cue_parts(cue):
    w, _, n = cue.partition("#")
    return w, int(n or 0)

def check(P):
    lines = {l[0]: l for l in P["LINES"]}
    errs = []
    for sh in P["SHOTS"]:
        if sh["line"] not in lines: errs.append(f"{sh['id']}: unknown line {sh['line']}")
        elif sh["cue"]:
            w, n = cue_parts(sh["cue"]); toks = [norm(x) for x in untag(lines[sh["line"]][2]).split() if norm(x)]
            if toks.count(w) <= n: errs.append(f"{sh['id']}: cue '{sh['cue']}' not in {sh['line']}")
        if not sh["use"] and not sh["desc"] and not sh["ref"]: errs.append(f"{sh['id']}: no description")
        for c in sh["cast"]:
            if c not in P["SHEETS"]: errs.append(f"{sh['id']}: unknown cast {c}")
    for c in P["CARDS"]:
        if c[0] not in lines: errs.append(f"card after unknown line {c[0]}")
    ids = [s["id"] for s in P["SHOTS"]]
    if len(ids) != len(set(ids)): errs.append("duplicate shot ids")
    if errs: sys.exit("PLAN ERRORS:\n  " + "\n  ".join(errs))
    chars = sum(len(l[2]) for l in P["LINES"])
    print(f"plan ok: {len(P['LINES'])} lines ({chars} chars incl. tags), {len(P['SHOTS'])} shots, {len(P['CARDS'])} cards")

def shot_file(P, sid):
    sh = next(s for s in P["SHOTS"] if s["id"] == sid)
    if sh["use"] and sh["use"].startswith("S"): return shot_file(P, sh["use"])
    return sh["use"] or f"{sid}.png"

def jobs(d, P):
    chardir = os.path.join(os.path.dirname(d), "characters")
    out, md = [], [f"# {os.path.basename(d).upper()} image jobs (generated by scripts/build_episode.py; edit plan.py, not this file)\n",
                   "Flow → Image → Nano Banana → 16:9 → 2 variations → attach the listed reference files → save the pick to `images/<file>`.\n"]
    imgdir = os.path.join(d, "images")
    for f, desc in P["SHEET_PROMPTS"].items():
        p = (f"Create a professional character reference sheet for an ORIGINAL cartoon character in premium flat-colour editorial illustration "
             f"(modern graphic-novel style): ink-black outlines with variable stroke weight, flat colours with one soft cel-shadow tone, subtle paper grain, "
             f"on a clean matte dark charcoal-grey background with faint grid lines, landscape 16:9. Match the drawing style of the attached hero sheet exactly. "
             f"{desc} Show the SAME character three times in a row, full body, same scale: LEFT front view, CENTRE strict side profile facing right, "
             f"RIGHT large head-and-shoulders close-up with a clear expression. Small grey labels FRONT, SIDE, FACE; no other text.")
        out.append({"file": f, "kind": "sheet", "refs": ["sheetA.png"], "prompt": p, "done": os.path.exists(os.path.join(chardir, f))})
    for sh in P["SHOTS"]:
        if sh["use"]: continue
        refs = [r for c in sh["cast"] for r in P["SHEETS"][c]]
        if sh["ref"]: refs.append(shot_file(P, sh["ref"]))
        head = []
        if sh["cast"]: head.append("Use the attached character reference sheets as exact references for the characters.")
        if sh["ref"]: head.append("Use the attached scene image as the reference for the same location, camera angle and art style.")
        desc = sh["desc"] or "The same frame as the attached scene image."
        p = " ".join(head + [desc, f"Setting: {P['L'][sh['place']]}." if sh["place"] else "", sh["light"],
                             " ".join({**LOCK, **P.get("LOCK", {})}[c] for c in sh["cast"]), STYLE, FACES, RULES,
                             CAP_HERO if "hero" in sh["cast"] else CAP_NONE]).replace("  ", " ").strip()
        out.append({"file": f"{sh['id']}.png", "kind": "shot", "line": sh["line"], "refs": refs, "prompt": p,
                    "done": os.path.exists(os.path.join(imgdir, f"{sh['id']}.png"))})
    json.dump(out, open(os.path.join(d, "IMAGE_JOBS.json"), "w"), indent=1)
    for j in out:
        md.append(f"## {j['file']}  {'(done)' if j['done'] else ''}\nRefs: {', '.join(j['refs'])}\n```\n{j['prompt']}\n```\n")
    open(os.path.join(d, "IMAGE_PROMPTS.md"), "w").write("\n".join(md))
    print(f"{len(out)} image jobs ({sum(not j['done'] for j in out)} to do) -> IMAGE_JOBS.json, IMAGE_PROMPTS.md")

def voice(d, P):
    vd = os.path.join(d, "voice"); os.makedirs(vd, exist_ok=True)
    todo = [l for l in P["LINES"] if not os.path.exists(os.path.join(vd, l[0] + ".words.json"))]
    print(f"voice: {len(todo)} takes to generate, {sum(len(l[2]) for l in todo)} chars")
    for lid, spk, text in todo:
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "eleven_tts.py"), "-", os.path.join(vd, lid), "--voice", P["VOICES"][spk],
                            "--model", "eleven_v3", "--stability", "0.5"], input=text, text=True, capture_output=True)
        print(lid, (r.stdout or r.stderr).strip()[-160:])
        if r.returncode: sys.exit(f"voice failed at {lid}; finished takes are kept, rerun to continue")

def edit(d, ep, P):
    vd, pub = os.path.join(d, "voice"), os.path.join(ROOT, "public", ep)
    os.makedirs(pub, exist_ok=True)
    tempo, gap = P.get("TEMPO", 1.0), P.get("GAP", 0.42)  # tempo > 1 speeds takes up without changing pitch (originals kept)
    def take(lid, text):  # recorded take, or (preview) an estimate at ~2.3 words/s so the edit can be seen before the voice exists
        f = os.path.join(vd, lid + ".words.json")
        if os.path.exists(f): return [{**w, "start": w["start"] / tempo, "end": w["end"] / tempo} for w in json.load(open(f))]
        ws = untag(text).split(); return [{"word": w, "start": i / 2.3, "end": (i + 1) / 2.3} for i, w in enumerate(ws)]
    words = {l[0]: take(l[0], l[2]) for l in P["LINES"]}
    missing = [l[0] for l in P["LINES"] if not os.path.exists(os.path.join(vd, l[0] + ".mp3"))]
    if missing: print(f"PREVIEW: {len(missing)} lines have no voice take yet (estimated timing, silent): {missing[0]}..{missing[-1]}")
    cards_after = {c[0]: c for c in P["CARDS"]}
    # timeline: lines end to end, a short breath between lines, cards in their own pauses
    t, vat, cards, audio = 0.6, {}, [], []
    for lid, spk, _ in P["LINES"]:
        vat[lid] = round(t, 3)
        src, dst = os.path.join(vd, lid + ".mp3"), os.path.join(pub, lid + ".mp3")
        if lid not in missing:
            if tempo == 1.0: shutil.copyfile(src, dst)
            else: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter:a", f"atempo={tempo}", "-b:a", "192k", dst], check=True)
            audio.append({"src": f"{ep}/{lid}.mp3", "at": vat[lid]})
        t += words[lid][-1]["end"] + gap
        if lid in cards_after:
            _, dur, kind, title, sub = cards_after[lid]
            cards.append({"t0": round(t, 3), "t1": round(t + dur, 3), "kind": kind, "title": title, "sub": sub}); t += dur + 0.35
    end = t + 0.4
    def at(lid, cue):
        if not cue: return max(0, vat[lid] - 0.08)
        w, n = cue_parts(cue); hits = [x for x in words[lid] if norm(x["word"]) == w]
        if len(hits) <= n: sys.exit(f"cue '{cue}' not spoken in {lid} take (check the take or the cue)")
        return vat[lid] + hits[n]["start"] - 0.08
    shots = sorted(P["SHOTS"], key=lambda s: at(s["line"], s["cue"]))
    beats, imgdir = [], os.path.join(d, "images")
    for i, sh in enumerate(shots):
        t0 = at(sh["line"], sh["cue"]); t1 = at(shots[i + 1]["line"], shots[i + 1]["cue"]) if i + 1 < len(shots) else end
        f = shot_file(P, sh["id"]); b = {"t0": round(t0, 3), "t1": round(t1, 3)}
        if f != "BLACK":
            src = os.path.join(imgdir, f) if os.path.exists(os.path.join(imgdir, f)) else None
            if src: shutil.copyfile(src, os.path.join(pub, f)); b["img"] = f"{ep}/{f}"
            else: b["pending"] = f"{sh['id']}: {sh['desc'][:90]}"
        b["from"], b["to"] = CAMS[sh["cam"]]
        for fx in sh["fx"]:
            if fx == "shake": b["shake"] = [[round(t0 + 0.02, 3), 22, 0.8]]
            elif fx == "flicker": b["flicker"] = [[round(t0 + 0.04, 3), 0.35]]
            elif fx == "dust": b["dust"] = 0.6
            elif fx in GLOWS: b["glow"] = {"x": 0.5, "y": 0.55, "r": 0.7, "color": GLOWS[fx], "pulse": 2.5 if fx != "glowRed" else 8}
        beats.append(b)
    # outro: e.g. [("end", 3.0, "TO BE CONTINUED...", ""), ("title", 2.4, "THE WORLD BELOW", "EPISODE 1")]
    for kind, d, title, sub in P.get("OUTRO", [("title", 2.2, "THE END", "")]):
        cards.append({"t0": round(end, 3), "t1": round(end + d, 3), "kind": kind, "title": title, "sub": sub}); end += d
    dur = round(end, 3)
    # sound bed, placed on the same cues
    A = lambda lid, cue: round(at(lid, cue), 3)
    if "AMB" not in P: sys.exit("plan.py needs AMB(A, dur) -> sound-bed cues (see s1e1/plan.py)")
    amb = {"dur": dur, **P["AMB"](A, dur)}  # A(line, cue) = time of a word; cues live with the story, not here
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "make_ambience.py"), os.path.join(pub, "amb.wav"), json.dumps(amb)], check=True)
    audio.insert(0, {"src": f"{ep}/amb.wav", "at": 0, "volume": 0.85})
    ep_obj = {"dur": dur, "beats": beats, "cards": cards, "audio": audio}
    ts = (f"// GENERATED by scripts/build_episode.py from episodes/{ep}/plan.py. Do not edit; rerun the build.\n"
          f"import {{ Episode }} from \"./engine\";\nexport const EP_{ep.upper()}: Episode = {json.dumps(ep_obj)};\n")
    open(os.path.join(ROOT, "src", "videos", "photo", f"{ep}.ts"), "w").write(ts)
    pending = sum("pending" in b for b in beats)
    print(f"edit: {dur:.1f} s ({dur / 60:.2f} min), {len(beats)} shots, {pending} images pending, {len(cards)} cards")

def subs(d, ep, P, max_chars=42, max_dur=4.2):
    """SubRip captions from the same timeline as the edit: each line is split into captions of <= 2 x max_chars
    characters, breaking at sentence ends first, each caption timed from its first word to its last word."""
    vd, tempo, gap = os.path.join(d, "voice"), P.get("TEMPO", 1.0), P.get("GAP", 0.42)
    cards_after = {c[0]: c for c in P["CARDS"]}
    fmt = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(round(x % 1 * 1000)) % 1000:03d}"
    t, caps = 0.6, []
    for lid, spk, text in P["LINES"]:
        words = [{**w, "start": w["start"] / tempo + t, "end": w["end"] / tempo + t} for w in json.load(open(os.path.join(vd, lid + ".words.json")))]
        spoken = untag(text).split()
        if len(spoken) != len(words): spoken = [w["word"] for w in words]  # fall back to the recognised words if counts differ
        cur = []
        for i, (w, txt) in enumerate(zip(words, spoken)):
            cur.append((w, txt))
            line = " ".join(x[1] for x in cur)
            end_sentence = txt.endswith((".", "?", "!", "...", ":"))
            nxt = len(line) + 1 + (len(spoken[i + 1]) if i + 1 < len(spoken) else 0)
            if i + 1 == len(words) or nxt > 2 * max_chars or (end_sentence and len(line) > 18) or w["end"] - cur[0][0]["start"] > max_dur:
                caps.append((cur[0][0]["start"], w["end"] + 0.15, line)); cur = []
        t += json.load(open(os.path.join(vd, lid + ".words.json")))[-1]["end"] / tempo + gap
        if lid in cards_after: t += cards_after[lid][1] + 0.35
    def wrap(line):  # balance into at most 2 lines
        if len(line) <= max_chars: return line
        ws, best = line.split(), None
        for k in range(1, len(ws)):
            a, b = " ".join(ws[:k]), " ".join(ws[k:])
            if len(a) <= max_chars and len(b) <= max_chars and (best is None or abs(len(a) - len(b)) < abs(len(best[0]) - len(best[1]))): best = (a, b)
        return "\n".join(best) if best else line
    out = []
    for i, (a, b, line) in enumerate(caps):
        b = min(b, caps[i + 1][0] - 0.02) if i + 1 < len(caps) else b
        out.append(f"{i + 1}\n{fmt(a)} --> {fmt(b)}\n{wrap(line)}\n")
    path = os.path.join(d, f"{ep.upper()}.en.srt")
    open(path, "w", encoding="utf-8").write("\n".join(out))
    print(f"subs: {len(caps)} captions -> {path}")

if __name__ == "__main__":
    path, steps = sys.argv[1], sys.argv[2:] or ["check"]
    d, P = load(path)
    ep = os.path.basename(path.rstrip("/"))  # output id, e.g. s1e1
    check(P)
    for s in steps:
        if s == "jobs": jobs(d, P)
        elif s == "voice": voice(d, P)
        elif s == "edit": edit(d, ep, P)
        elif s == "subs": subs(d, ep, P)

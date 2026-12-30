# Place a whole Google Flow "Download project" export into the posts, using inbox/flow_batch.json from build.py.
#   python3 scripts/flow_import.py <export.zip | folder>   unpack, pair files with jobs, draw inbox/flow_sheet.png, write inbox/flow_map.json
#   python3 scripts/flow_import.py --apply                 copy every mapped file to its job path (images saved as PNG)
# Pairing: files are sorted by time, split by type (image / video) and shape (3:4-ish vs 9:16), and paired in job order inside
# each group. Flow may not keep the order, so ALWAYS look at the contact sheet: each tile shows the job number and the start of
# its prompt. If a pair is wrong, swap the "file" values in inbox/flow_map.json (set "file": null to skip a job), then --apply.
import datetime, json, os, shutil, subprocess, sys, zipfile
from PIL import Image, ImageDraw, ImageFont
from common import ROOT, FONT

INBOX = os.path.join(ROOT, "inbox")
IMG, VID = (".png", ".jpg", ".jpeg", ".webp"), (".mp4", ".mov", ".webm")

def unpack(src):
    """Copy only media files out of the export into a fresh folder; names are flattened, nothing is executed."""
    out = os.path.join(INBOX, "flow_download_" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
    os.makedirs(out)
    if zipfile.is_zipfile(src):
        with zipfile.ZipFile(src) as z:
            for i, info in enumerate(z.infolist()):
                name = os.path.basename(info.filename)
                if info.is_dir() or not name.lower().endswith(IMG + VID): continue
                dst = os.path.join(out, f"{i:03d}_{name}")
                with z.open(info) as f, open(dst, "wb") as g: shutil.copyfileobj(f, g)
                t = datetime.datetime(*info.date_time).timestamp()
                os.utime(dst, (t, t))
    else:
        for root, _, names in os.walk(src):
            for name in names:
                if name.lower().endswith(IMG + VID):
                    shutil.copy2(os.path.join(root, name), os.path.join(out, name))
    return out

def shape(path):
    if path.lower().endswith(VID):
        w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                        "-of", "csv=p=0", path], capture_output=True, text=True, check=True).stdout.strip().split(","))
    else:
        w, h = Image.open(path).size
    return "tall" if w / h < 0.66 else "wide" if w / h > 1.2 else "portrait"  # 9:16 = 0.56, 3:4 = 0.75, 4:5 = 0.8

def job_shape(aspect):
    return "tall" if "9:16" in aspect else "portrait"

def first_frame(path):
    if not path.lower().endswith(VID): return Image.open(path).convert("RGB")
    tmp = path + ".jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1", "-i", path, "-frames:v", "1", tmp], check=True)
    return Image.open(tmp).convert("RGB")

def pair(src):
    jobs = json.load(open(os.path.join(INBOX, "flow_batch.json")))
    folder = unpack(src)
    files = sorted((os.path.join(folder, f) for f in os.listdir(folder) if f.lower().endswith(IMG + VID)), key=lambda p: (os.path.getmtime(p), p))
    pools = {}
    for f in files:
        pools.setdefault(("video" if f.lower().endswith(VID) else "image", shape(f)), []).append(f)
    mapping = []
    for j in jobs:
        pool = pools.get((j["kind"], job_shape(j["aspect"])), [])
        mapping.append({**j, "file": pool.pop(0) if pool else None})
    extra = [f for pool in pools.values() for f in pool]
    json.dump(mapping, open(os.path.join(INBOX, "flow_map.json"), "w"), indent=1, ensure_ascii=False)
    sheet(mapping, extra)
    print(f"{len(files)} files, {len(jobs)} jobs, {sum(m['file'] is None for m in mapping)} jobs without a file, {len(extra)} unused files")
    print("check inbox/flow_sheet.png, fix inbox/flow_map.json if needed, then: python3 scripts/flow_import.py --apply")

def sheet(mapping, extra):
    tw, th, cols = 300, 460, 5
    tiles = [(f"#{m['job']} {m['kind']} {m['aspect'].split()[-1]}", m["prompt"][:70], m["file"]) for m in mapping] + \
            [("UNUSED", os.path.basename(f), f) for f in extra]
    rows = (len(tiles) + cols - 1) // cols
    img = Image.new("RGB", (cols * tw, rows * th), (20, 20, 20))
    d, big, small = ImageDraw.Draw(img), ImageFont.truetype(FONT, 30), ImageFont.truetype(FONT, 18)
    for i, (label, text, f) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * th
        if f:
            im = first_frame(f); im.thumbnail((tw - 10, th - 90)); img.paste(im, (x + 5, y + 5))
        else:
            d.text((x + 20, y + 150), "NO FILE", font=big, fill=(255, 80, 80))
        d.text((x + 6, y + th - 82), label, font=big, fill=(245, 197, 24))
        d.text((x + 6, y + th - 44), text[:34], font=small, fill=(220, 220, 220))
        d.text((x + 6, y + th - 24), text[34:70], font=small, fill=(220, 220, 220))
    img.save(os.path.join(INBOX, "flow_sheet.png"))

def apply():
    for m in json.load(open(os.path.join(INBOX, "flow_map.json"))):
        if not m["file"]: print("skip  #", m["job"], m["path"]); continue
        dst = os.path.join(ROOT, m["path"])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if m["kind"] == "image": Image.open(m["file"]).convert("RGB").save(dst)
        else: shutil.copyfile(m["file"], dst)
        print("saved #", m["job"], m["path"])
    print("now run: python3 scripts/build.py")

assert job_shape("portrait 9:16") == "tall" and job_shape("portrait 3:4") == "portrait"

if __name__ == "__main__":
    if sys.argv[1:] == ["--apply"]: apply()
    elif len(sys.argv) == 2: pair(sys.argv[1])
    else: sys.exit("usage: flow_import.py <export.zip|folder> | --apply")

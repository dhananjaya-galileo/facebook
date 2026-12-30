# News sources for Claude to choose from.
#   fetch [hours] : read the RSS feeds, keep stories from the last <hours> (default 48), newest first, drop ones already in
#                   registry.jsonl -> inbox/candidates.json (numbered list with age in hours)
#   history       : every fact and news story already posted (check picks against it)
#   trends        : backup for the Google Trends page: its public feed (about 10 searches per country, no rising/falling status),
#                   US first, then GB, AU, CA; last 4 hours first, then the last 24 hours
#   article <i>   : print the full article text of candidate i (Claude reads it before writing the post)
#   keywords <subject> [phrase ...] : what people type about a subject (US Google + YouTube autocomplete), and for each phrase
#                   how early it shows up while typing: fewer letters typed = more searched; "never" = nobody types it
import datetime, html, json, os, re, sys
from email.utils import parsedate_to_datetime
import xml.etree.ElementTree as ET
import requests
from common import ROOT, registry

FEEDS = {
    "biomed": ["https://www.sciencedaily.com/rss/health_medicine.xml", "https://medicalxpress.com/rss-feed/"],
    "science": ["https://www.sciencedaily.com/rss/top/science.xml", "https://phys.org/rss-feed/", "https://www.sciencealert.com/feed"],
    "space": ["https://www.space.com/feeds.xml", "https://www.nasa.gov/feed/", "https://phys.org/rss-feed/space-news/", "https://www.universetoday.com/feed/"],
    "tech": ["https://techxplore.com/rss-feed/"],
}
UA = {"User-Agent": "Mozilla/5.0 (rss reader)"}
CANDIDATES = os.path.join(ROOT, "inbox", "candidates.json")
strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()

TRENDS_GEOS = ["US", "GB", "AU", "CA"]  # the order to search in: the next country only if the ones before lack topics

def age_hours(date):
    try: return (datetime.datetime.now(datetime.timezone.utc) - parsedate_to_datetime(date)).total_seconds() / 3600
    except Exception: return None

def fetch(hours=48):
    seen = {e.get("url") for e in registry()}
    items, urls = [], set()
    for cat, feeds in FEEDS.items():
        for f in feeds:
            try:
                root = ET.fromstring(requests.get(f, headers=UA, timeout=30).content)
            except Exception as e:
                print(f"skip feed {f}: {e}"); continue
            for it in list(root.iter("item"))[:15]:  # newest 15 per feed is plenty
                url = (it.findtext("link") or "").strip()
                if url and url not in seen and url not in urls:
                    urls.add(url)
                    items.append({"cat": cat, "title": strip(it.findtext("title")), "url": url,
                                  "summary": strip(it.findtext("description"))[:400], "date": it.findtext("pubDate") or ""})
    for it in items: it["age_h"] = age_hours(it["date"])
    items = sorted((it for it in items if it["age_h"] is None or it["age_h"] <= hours), key=lambda it: it["age_h"] if it["age_h"] is not None else 1e9)
    os.makedirs(os.path.dirname(CANDIDATES), exist_ok=True)
    json.dump(items, open(CANDIDATES, "w"), indent=1, ensure_ascii=False)
    for i, it in enumerate(items):
        age = f"{it['age_h']:4.0f}h" if it["age_h"] is not None else "   ?h"
        print(f"{i:3} {age} [{it['cat']}] {it['title']}")
    print(f"{len(items)} new candidates -> inbox/candidates.json")

def trends():
    ns = {"ht": "https://trends.google.com/trending/rss"}
    for g in TRENDS_GEOS:
        try:
            root = ET.fromstring(requests.get(f"https://trends.google.com/trending/rss?geo={g}", headers=UA, timeout=30).content)
        except Exception as e:
            print(f"skip trends {g}: {e}"); continue
        rows = []
        for it in root.iter("item"):
            news, age = it.find("ht:news_item/ht:news_item_title", ns), age_hours(it.findtext("pubDate") or "")
            if age is not None and age <= 24:
                rows.append((age, f"  {age:4.1f}h  {it.findtext('ht:approx_traffic', '', ns):>6}  {it.findtext('title')}  |  {strip(news.text) if news is not None else ''}"))
        rows.sort()
        for label, lo, hi in (("last 4 hours", -1, 4), ("earlier today", 4, 24)):
            print(f"== {g}, {label}"); print("\n".join(r for a, r in rows if lo < a <= hi) or "  (none)")

def article(i):
    c = json.load(open(CANDIDATES))[i]
    try:
        page = requests.get(c["url"], headers=UA, timeout=30).content.decode("utf-8", "replace")
        text = "\n\n".join(p for p in (strip(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", page, re.S)) if len(p) > 60)
    except Exception as e:
        text = f"(could not load the page: {e})"
    print(f"{c['title']}\n{c['url']}\n\nRSS SUMMARY: {c['summary']}\n\n{text[:9000]}")

def suggest(q, yt=False):
    u = "https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us" + ("&ds=yt" if yt else "")
    return [x.lower() for x in requests.get(u, params={"q": q}, headers=UA, timeout=15).json()[1]]

def typed(phrase, yt=False):
    """Fraction of the phrase typed before autocomplete offers it (word by word, then letter by letter in the last word); None = never."""
    last = phrase.rfind(" ") + 1
    for n in range(1, len(phrase) + 1):
        if (n >= last or phrase[n] == " ") and phrase in suggest(phrase[:n], yt): return n / len(phrase)

def keywords(subject, phrases):
    subject = subject.lower()
    for yt in (False, True):
        seen = []
        for q in [subject, f"what is {subject}", f"how {subject}", f"why {subject}", f"is {subject}", f"{subject} vs"]:
            seen += [x for x in suggest(q, yt) if x not in seen]
        print(("YouTube" if yt else "Google") + " searches:", " | ".join(seen))
    for p in phrases:
        g, y = typed(p.lower()), typed(p.lower(), True)
        print(f"  {p}: Google {f'{g:.0%} typed' if g else 'never'}, YouTube {f'{y:.0%} typed' if y else 'never'}")

def history():
    """Everything posted so far, to check new picks against (no repeated facts or stories, ever)."""
    for kind in ("fact", "news", "space"):
        rows = [e for e in registry() if e.get("kind") == kind]
        print(f"\n{kind.upper()} ({len(rows)})")
        for e in rows:
            print(f"  {e['date']}  {('#' + str(e['number'])) if 'number' in e else e.get('cat', ''):>6}  {e.get('format', ''):5}  {e['title']}")

if __name__ == "__main__":
    if sys.argv[1:2] == ["fetch"]: fetch(int(sys.argv[2]) if len(sys.argv) > 2 else 48)
    elif sys.argv[1:2] == ["trends"]: trends()
    elif sys.argv[1:2] == ["article"]: article(int(sys.argv[2]))
    elif sys.argv[1:2] == ["history"]: history()
    elif sys.argv[1:2] == ["keywords"] and len(sys.argv) > 2: keywords(sys.argv[2], sys.argv[3:])
    else: sys.exit("usage: news.py fetch [hours] | trends | article <i> | history | keywords <subject> [phrase ...]")

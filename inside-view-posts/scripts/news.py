# Topic research for Claude.
#   trends        : backup for the Google Trends page: its public feed (about 10 searches per country, no rising/falling status),
#                   US first, then GB, AU, CA; last 4 hours first, then the last 24 hours
#   history       : everything already made (check picks against it)
#   keywords <subject> [phrase ...] : what people type about a subject (US Google + YouTube autocomplete), and for each phrase
#                   how early it shows up while typing: fewer letters typed = more searched; "never" = nobody types it
import datetime, html, re, sys
from email.utils import parsedate_to_datetime
import xml.etree.ElementTree as ET
import requests
from common import registry

UA = {"User-Agent": "Mozilla/5.0 (rss reader)"}
strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()

TRENDS_GEOS = ["US", "GB", "AU", "CA"]  # the order to search in: the next country only if the ones before lack topics

def age_hours(date):
    try: return (datetime.datetime.now(datetime.timezone.utc) - parsedate_to_datetime(date)).total_seconds() / 3600
    except Exception: return None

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
    """Everything made so far, to check new picks against (nothing repeats, ever)."""
    for e in registry(): print(f"  {e['date']}  #{e['number']:<4} {e['format']:5} {e.get('topic') or '':20} {e['title']}")

if __name__ == "__main__":
    if sys.argv[1:2] == ["trends"]: trends()
    elif sys.argv[1:2] == ["history"]: history()
    elif sys.argv[1:2] == ["keywords"] and len(sys.argv) > 2: keywords(sys.argv[2], sys.argv[3:])
    else: sys.exit("usage: news.py trends | history | keywords <subject> [phrase ...]")

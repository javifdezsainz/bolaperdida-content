#!/usr/bin/env python3
"""Reference accounts (other creators) for /ideas: read their FULL public history and find what works.

  python3 tools/references.py scan <username>     # all posts → ideas/referencias/<username>-all.json + ranking
  python3 tools/references.py scan --all          # every account in ideas/referencias.json
  python3 tools/references.py top <username> [N]  # print the top N (default 30) by relative engagement

Data: Instagram Graph API «business discovery» (works for professional accounts): caption, likes,
comments, type, date, link. No views/reach/saves of other accounts. Relative engagement = (likes +
comments) / median of the posts published around it (±25 posts), so old and new posts compare fairly
as the account grows. Auth: system user token injected by the environment proxy for graph.facebook.com.
"""
import json, os, statistics, sys, time, urllib.parse, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "ideas", "referencias")
G = "https://graph.facebook.com/v21.0/17841453824369500"
FIELDS = "caption,like_count,comments_count,media_product_type,media_type,timestamp,permalink"


def get(fields):
    url = G + "?fields=" + urllib.parse.quote(fields, safe="(){},.")
    req = urllib.request.Request(url, headers={"Authorization": "Bearer proxy-injected"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:400]
            if attempt == 2:
                raise RuntimeError(body)
            time.sleep(5)


def scan(user):
    posts, after, info = [], None, {}
    while True:
        sub = "media.limit(100)" + (f".after({after})" if after else "")
        d = get(f"business_discovery.username({user}){{username,name,followers_count,media_count,{sub}{{{FIELDS}}}}}")["business_discovery"]
        info = {k: d.get(k) for k in ("username", "name", "followers_count", "media_count")}
        page = d.get("media", {})
        data = page.get("data", [])
        posts += data
        after = page.get("paging", {}).get("cursors", {}).get("after")
        if not data or not after:
            break
    posts.sort(key=lambda x: x["timestamp"])
    eng = [p.get("like_count", 0) + p.get("comments_count", 0) for p in posts]
    for i, p in enumerate(posts):
        window = eng[max(0, i - 25): i + 26]
        p["engagement"] = eng[i]
        p["relative"] = round(eng[i] / max(1, statistics.median(window)), 2)
    os.makedirs(OUT, exist_ok=True)
    json.dump({"account": info, "scanned": time.strftime("%Y-%m-%d"), "posts": posts},
              open(os.path.join(OUT, f"{user}-all.json"), "w"), ensure_ascii=False, indent=0)
    print(f"@{user}: {len(posts)} of {info.get('media_count')} posts read, {posts[0]['timestamp'][:10]} → {posts[-1]['timestamp'][:10]}")
    return posts


def top(user, n=30):
    d = json.load(open(os.path.join(OUT, f"{user}-all.json")))
    for p in sorted(d["posts"], key=lambda x: -x["relative"])[:n]:
        cap = (p.get("caption") or "").replace("\n", " ")[:95]
        print(f"{p['timestamp'][:10]} {p['media_product_type']:6} ×{p['relative']:5.1f} {p['engagement']:>7} {p['permalink']} | {cap}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
    elif a[0] == "scan":
        users = [r["username"] for r in json.load(open(os.path.join(ROOT, "ideas", "referencias.json")))] if a[1] == "--all" else [a[1]]
        for u in users:
            scan(u)
    elif a[0] == "top":
        top(a[1], int(a[2]) if len(a) > 2 else 30)

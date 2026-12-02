#!/usr/bin/env python3
"""Instagram (@bolaperdida.golf) metrics via the Meta Graph API.

Usage:
  python3 tools/instagram.py report            # table of every post with its metrics
  python3 tools/instagram.py report --json     # same, as JSON
  python3 tools/instagram.py comments [N]      # latest comments on the last N posts (default 10)

Auth: system user token ("claude-empleado", never expires) saved as a network secret for
graph.facebook.com in the "Bola Perdida content" environment. The proxy injects it; nothing
secret is read or stored here.
"""
import json, sys, urllib.request, urllib.error

G = "https://graph.facebook.com/v21.0"
IG_ID = "17841453824369500"  # @bolaperdida.golf
REEL_METRICS = "views,reach,saved,shares,likes,comments,total_interactions,ig_reels_avg_watch_time,ig_reels_video_view_total_time"
POST_METRICS = "views,reach,saved,shares,likes,comments,total_interactions"


def get(path, **params):
    q = "&".join(f"{k}={v}" for k, v in params.items())
    req = urllib.request.Request(f"{G}/{path}?{q}", headers={"Authorization": "Bearer proxy-injected"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return {"error": json.loads(e.read().decode() or "{}").get("error", {})}


def media(limit=50):
    return get(f"{IG_ID}/media", fields="id,caption,media_type,media_product_type,timestamp,permalink,like_count,comments_count", limit=limit).get("data", [])


def insights(m):
    metrics = REEL_METRICS if m.get("media_product_type") == "REELS" else POST_METRICS
    d = get(f"{m['id']}/insights", metric=metrics)
    if "error" in d:  # retry metric by metric (some aren't available for every media type)
        out = {}
        for k in metrics.split(","):
            r = get(f"{m['id']}/insights", metric=k)
            for x in r.get("data", []):
                out[x["name"]] = x["values"][0]["value"]
        return out
    return {x["name"]: x["values"][0]["value"] for x in d.get("data", [])}


def report(as_json=False):
    acct = get(IG_ID, fields="username,followers_count,media_count")
    rows = []
    for m in media():
        i = insights(m)
        rows.append({
            "date": m["timestamp"][:10], "type": m.get("media_product_type") if m.get("media_product_type") == "REELS" else m["media_type"],
            "hook": (m.get("caption") or "").split("\n")[0][:55], "permalink": m.get("permalink"), **i,
        })
    if as_json:
        print(json.dumps({"account": acct, "posts": rows}, ensure_ascii=False, indent=1)); return
    print(f"@{acct.get('username')} · {acct.get('followers_count')} followers · {acct.get('media_count')} posts\n")
    cols = ["date", "type", "views", "reach", "likes", "comments", "saved", "shares", "ig_reels_avg_watch_time"]
    print(" | ".join(["hook"] + cols))
    for r in rows:
        awt = r.get("ig_reels_avg_watch_time")
        r = {**r, "ig_reels_avg_watch_time": f"{awt/1000:.1f}s" if isinstance(awt, (int, float)) else "-"}
        print(" | ".join([r["hook"]] + [str(r.get(c, "-")) for c in cols]))


def comments(n=10):
    for m in media(n):
        c = get(f"{m['id']}/comments", fields="id,text,username,timestamp", limit=50).get("data", [])
        if c:
            print(f"== {m['timestamp'][:10]} {(m.get('caption') or '')[:40]!r}")
            for x in c:
                print(f"  @{x.get('username')}: {x['text']}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "report":
        report("--json" in sys.argv)
    elif cmd == "comments":
        comments(int(sys.argv[2]) if len(sys.argv) > 2 else 10)

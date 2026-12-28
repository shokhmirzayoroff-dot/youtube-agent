"""Read-only look at what is being watched on YouTube (official Data API). Prints one JSON line per video.

  python scripts/research.py queries.json      # [{"q": "...", "region": "UZ", "days": 60, "length": "short"}, ...]

Cost: 100 quota units per query (10,000 a day are shared with the uploads), so keep it under about 25 queries a day.
"""
import datetime, json, sys

import requests

from upload import access_token

API = "https://www.googleapis.com/youtube/v3/"


def main():
    H = {"Authorization": f"Bearer {access_token('uz')}"}

    def get(path, **p):
        r = requests.get(API + path, params=p, headers=H, timeout=30)
        if r.status_code != 200:
            print("ERROR", path, p.get("q") or p.get("regionCode"), r.status_code, r.text[:200].replace("\n", " "), flush=True)
            return []
        return r.json().get("items", [])

    qs = json.loads(open(sys.argv[1]).read())[:25]
    found, now = {}, datetime.datetime.now(datetime.timezone.utc)
    for n, q in enumerate(qs):
        if q.get("chart"):
            items = get("videos", part="id", chart="mostPopular", regionCode=q["region"], videoCategoryId=q["chart"], maxResults=50)
            ids = [i["id"] for i in items]
        else:
            after = (now - datetime.timedelta(days=q.get("days", 60))).strftime("%Y-%m-%dT%H:%M:%SZ")
            p = dict(part="id", type="video", q=q["q"], order="viewCount", publishedAfter=after, maxResults=50)
            if q.get("length"): p["videoDuration"] = q["length"]
            if q.get("region"): p["regionCode"] = q["region"]
            if q.get("lang"): p["relevanceLanguage"] = q["lang"]
            ids = [i["id"]["videoId"] for i in get("search", **p)]
        for r, i in enumerate(ids):
            found.setdefault(i, []).append([n, r + 1])
    ids, vids = list(found), []
    for a in range(0, len(ids), 50):
        vids += get("videos", part="snippet,statistics,contentDetails", id=",".join(ids[a:a + 50]))
    ch, cid = {}, list({v["snippet"]["channelId"] for v in vids})
    for a in range(0, len(cid), 50):
        for c in get("channels", part="statistics,snippet", id=",".join(cid[a:a + 50])):
            ch[c["id"]] = [int(c["statistics"].get("subscriberCount", 0)), int(c["statistics"].get("videoCount", 0)), c["snippet"].get("country", "")]
    for v in vids:
        s, st = v["snippet"], v["statistics"]
        print("VIDEO " + json.dumps(dict(id=v["id"], q=found[v["id"]], t=s["title"], c=s["channelTitle"], ch=ch.get(s["channelId"]), d=s["publishedAt"][:10],
              len=v["contentDetails"]["duration"], v=int(st.get("viewCount", 0)), l=int(st.get("likeCount", 0)), k=int(st.get("commentCount", 0)),
              lang=s.get("defaultAudioLanguage", ""), tags=s.get("tags", [])[:6]), ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()

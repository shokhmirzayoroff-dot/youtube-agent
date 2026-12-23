"""Upload a finished Short to YouTube and schedule it.

  python scripts/upload.py out/uz-2026-12-16.meta.json --publish-at 2026-12-16T13:00:00Z

Needs environment variables (stored as GitHub Actions secrets, never in the repo):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN_UZ / YT_REFRESH_TOKEN_EN
"""
import argparse, datetime, json, os, sys, time
from pathlib import Path

import requests

TOKEN_URL = "https://oauth2.googleapis.com/token"
UPLOAD_URL = "https://www.googleapis.com/upload/youtube/v3/videos"
CHUNK = 8 * 1024 * 1024


def access_token(channel):
    r = requests.post(TOKEN_URL, data={
        "client_id": os.environ["YT_CLIENT_ID"].strip(),
        "client_secret": os.environ["YT_CLIENT_SECRET"].strip(),
        "refresh_token": os.environ[f"YT_REFRESH_TOKEN_{channel.upper()}"].strip(),
        "grant_type": "refresh_token",
    }, timeout=30)
    if r.status_code != 200:
        if "expired or revoked" in r.text or "invalid_grant" in r.text:
            print(f"::error::YouTube access for the {channel} channel has expired or was revoked. "
                  f"Make a new refresh token (scripts/get-token.ps1) and update the secret YT_REFRESH_TOKEN_{channel.upper()}.")
        sys.exit(f"Token refresh failed: {r.status_code} {r.text}")
    tok = r.json()["access_token"].strip()
    if any(c.isspace() for c in tok):
        sys.exit("::error::Google returned an unusable access token. Check that the secret "
                 f"YT_REFRESH_TOKEN_{channel.upper()} holds only the refresh token (starts with 1//), nothing else.")
    return tok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("meta")
    ap.add_argument("--publish-at", help="UTC time, e.g. 2026-12-16T13:00:00Z. Omit to publish now.")
    ap.add_argument("--private", action="store_true", help="Upload as private without a publish time.")
    a = ap.parse_args()

    meta_path = Path(a.meta)
    meta = json.loads(meta_path.read_text())
    video = meta_path.parent / meta["video"]
    lang = meta["language"]

    status = {"selfDeclaredMadeForKids": bool(meta.get("madeForKids")), "containsSyntheticMedia": False}
    if a.private:
        status["privacyStatus"] = "private"
    elif a.publish_at and datetime.datetime.fromisoformat(a.publish_at.replace("Z", "+00:00")) > \
            datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=15):
        status["privacyStatus"] = "private"  # YouTube makes it public at publishAt
        status["publishAt"] = a.publish_at
    else:
        status["privacyStatus"] = "public"

    body = {
        "snippet": {
            "title": meta["title"][:100],
            "description": meta.get("description", ""),
            "tags": meta.get("tags", []),
            "categoryId": str(meta.get("category", "27")),  # 27 = Education, 1 = Film & Animation
            "defaultLanguage": lang,
            "defaultAudioLanguage": lang,
        },
        "status": status,
    }

    token = access_token(meta["channel"])
    size = video.stat().st_size
    r = requests.post(UPLOAD_URL, params={"uploadType": "resumable", "part": "snippet,status"},
                      headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8",
                               "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
                      data=json.dumps(body), timeout=60)
    if r.status_code != 200:
        sys.exit(f"Could not start upload: {r.status_code} {r.text}")
    session = r.headers["Location"]

    sent = 0
    with open(video, "rb") as f:
        while sent < size:
            chunk = f.read(CHUNK)
            end = sent + len(chunk) - 1
            for attempt in range(5):
                try:
                    r = requests.put(session, data=chunk, timeout=300, headers={
                        "Authorization": f"Bearer {token}", "Content-Range": f"bytes {sent}-{end}/{size}"})
                    break
                except requests.RequestException as e:
                    print("retry", attempt, e, flush=True)
                    time.sleep(2 ** attempt)
            else:
                sys.exit("Upload failed after retries")
            if r.status_code in (200, 201):
                break
            if r.status_code != 308:
                sys.exit(f"Upload error: {r.status_code} {r.text}")
            sent = int(r.headers.get("Range", f"bytes=0-{end}").split("-")[1]) + 1
            print(f"uploaded {sent * 100 // size}%", flush=True)

    vid = r.json()
    if meta.get("thumbnail"):  # custom cover, regular videos only; the channel must be phone-verified
        t = requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set", params={"videoId": vid["id"]},
                          headers={"Authorization": f"Bearer {token}", "Content-Type": "image/jpeg"},
                          data=(meta_path.parent / meta["thumbnail"]).read_bytes(), timeout=120)
        print("Thumbnail set" if t.status_code == 200 else f"::warning::Thumbnail not set: {t.status_code} {t.text[:300]}")
    link = f"https://www.youtube.com/watch?v={vid['id']}" if meta.get("long") else f"https://youtube.com/shorts/{vid['id']}"
    print(f"UPLOADED {link}  status={vid['status'].get('privacyStatus')} "
          f"publishAt={vid['status'].get('publishAt')}")


if __name__ == "__main__":
    main()

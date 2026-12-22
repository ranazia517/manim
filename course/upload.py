"""Upload finished lessons to YouTube with the channel owner's own Google key.

    python upload.py signin
    python upload.py upload <folder> --privacy private 2.4 1.1
    python upload.py upload <folder> --privacy private --all --limit 90 --dry-run

<folder> holds one finished folder per lesson, as finish.sh leaves them. Each
upload is written to the lesson's links.json, so a rerun skips it. The README
says how to make the key.
"""

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

import requests

CHANNEL = "UC3Iblfl2jbInebSTvGJpl6A"  # @rana.zia.ur-rehman
OAUTH = os.environ.get("YOUTUBE_OAUTH_URL", "https://oauth2.googleapis.com")
API = os.environ.get("YOUTUBE_API_URL", "https://www.googleapis.com")
TOKEN = Path(os.environ.get("YOUTUBE_TOKEN_FILE", "~/.config/course-youtube/token.json")).expanduser()
# The widest YouTube permission that Google's code sign-in allows. It covers
# videos and thumbnails, but not captions.
SCOPE = "https://www.googleapis.com/auth/youtube"
CATEGORIES = {"Education": "27"}
CHUNK = 8 * 1024 * 1024
TIMEOUT = 120


def key():
    try:
        return {"client_id": os.environ["YOUTUBE_CLIENT_ID"],
                "client_secret": os.environ["YOUTUBE_CLIENT_SECRET"]}
    except KeyError as missing:
        sys.exit(f"{missing.args[0]} is not set. See 'Upload to YouTube' in README.md.")


def explain(response):
    """Google's own reason for a refusal, never the request that caused it."""
    try:
        error = response.json()["error"]
        if isinstance(error, str):
            return f"{response.status_code} {error}"
        reasons = ", ".join(e.get("reason", "") for e in error.get("errors", []))
        return f"{response.status_code} {reasons}: {error.get('message', '')}"
    except (ValueError, KeyError, TypeError):
        return f"{response.status_code} {response.reason}"


def signin():
    client = key()
    r = requests.post(f"{OAUTH}/device/code", timeout=TIMEOUT,
                      data={"client_id": client["client_id"], "scope": SCOPE})
    if not r.ok:
        sys.exit(f"Google refused to start the sign-in: {explain(r)}")
    code = r.json()
    print(f"Open {code['verification_url']} and enter {code['user_code']}", flush=True)
    wait, end = code.get("interval", 5), time.time() + code["expires_in"]
    while time.time() < end:
        time.sleep(wait)
        r = requests.post(f"{OAUTH}/token", timeout=TIMEOUT, data={
            **client, "device_code": code["device_code"],
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code"})
        if r.ok:
            TOKEN.parent.mkdir(parents=True, exist_ok=True)
            with open(os.open(TOKEN, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f:
                json.dump({"refresh_token": r.json()["refresh_token"]}, f)
            print(f"Signed in to {Channel().title}")
            return
        error = r.json().get("error")
        if error == "slow_down":
            wait += 5
        elif error != "authorization_pending":
            sys.exit(f"Sign-in failed: {explain(r)}")
    sys.exit("The code expired. Run signin again.")


class Channel:
    """The signed-in channel. Refuses to work on any channel but CHANNEL."""

    def __init__(self):
        if not TOKEN.exists():
            sys.exit("Not signed in. Run: python upload.py signin")
        self.refresh_token = json.loads(TOKEN.read_text())["refresh_token"]
        self.expires = 0
        items = self.get("channels", part="snippet", mine="true").get("items", [])
        if [c["id"] for c in items] != [CHANNEL]:
            names = ", ".join(c["snippet"]["title"] for c in items) or "no channel"
            sys.exit(f"Signed in to the wrong channel ({names}). Run signin again.")
        self.title = items[0]["snippet"]["title"]

    def headers(self):
        if time.time() > self.expires - 300:
            r = requests.post(f"{OAUTH}/token", timeout=TIMEOUT, data={
                **key(), "refresh_token": self.refresh_token, "grant_type": "refresh_token"})
            if not r.ok:
                sys.exit(f"The sign-in no longer works ({explain(r)}). Run signin again.")
            self.access, self.expires = r.json()["access_token"], time.time() + r.json()["expires_in"]
        return {"Authorization": f"Bearer {self.access}"}

    def get(self, path, **params):
        r = requests.get(f"{API}/youtube/v3/{path}", params=params, headers=self.headers(), timeout=TIMEOUT)
        if not r.ok:
            sys.exit(f"YouTube refused to read {path}: {explain(r)}")
        return r.json()

    def lessons(self, pages=10):
        """Lesson number to video id, from the channel's newest uploads."""
        found, page = {}, {}
        for _ in range(pages):
            r = self.get("playlistItems", part="snippet", maxResults=50, playlistId="UU" + CHANNEL[2:], **page)
            for item in r.get("items", []):
                number = lesson_number(item["snippet"]["title"])
                if number:
                    found[number] = item["snippet"]["resourceId"]["videoId"]
            if "nextPageToken" not in r:
                break
            page = {"pageToken": r["nextPageToken"]}
        return found

    def upload(self, video, details, privacy):
        size = video.stat().st_size
        r = requests.post(
            f"{API}/upload/youtube/v3/videos", timeout=TIMEOUT,
            params={"uploadType": "resumable", "part": "snippet,status", "notifySubscribers": "false"},
            headers={**self.headers(), "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
            json={"snippet": {"title": details["title"], "description": details["description"],
                              "tags": details["tags"], "categoryId": CATEGORIES[details["category"]],
                              "defaultLanguage": details["language"], "defaultAudioLanguage": details["language"]},
                  "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False}})
        if not r.ok:
            sys.exit(f"YouTube refused the upload: {explain(r)}")
        session, sent, failures, ask = r.headers["Location"], 0, 0, False
        with video.open("rb") as f:
            while True:
                # After a failure, ask how much arrived instead of sending it again.
                f.seek(sent)
                chunk = b"" if ask else f.read(CHUNK)
                span = f"{sent}-{sent + len(chunk) - 1}" if chunk else "*"
                try:
                    r = requests.put(session, data=chunk, timeout=TIMEOUT, allow_redirects=False,
                                     headers={**self.headers(), "Content-Range": f"bytes {span}/{size}"})
                except requests.RequestException:
                    r = None
                if r is not None and r.status_code in (200, 201):
                    return r.json()["id"]
                if r is not None and r.status_code == 308:
                    sent, ask = int(r.headers.get("Range", "bytes=0--1").split("-", 1)[1]) + 1, False
                elif r is None or r.status_code >= 500:
                    failures, ask = failures + 1, True
                    if failures > 5:
                        sys.exit("The upload kept failing. Check the channel, then run again.")
                    time.sleep(2 ** failures)
                else:
                    sys.exit(f"YouTube stopped the upload: {explain(r)}")

    def thumbnail(self, video_id, image):
        r = requests.post(f"{API}/upload/youtube/v3/thumbnails/set", timeout=TIMEOUT,
                          params={"videoId": video_id, "uploadType": "media"},
                          headers={**self.headers(), "Content-Type": "image/png"}, data=image.read_bytes())
        return None if r.ok else explain(r)


def lesson_number(title):
    """2.4 from 'The Dot Product ... | ML Math 2.4' (or '... Math for Machine Learning 2.4')."""
    match = re.search(r"\| (?:ML Math|Math for Machine Learning) (\d+\.\d+)$", title)
    return match and match[1]


def save(path, links):
    new = path.with_suffix(".new")
    new.write_text(json.dumps(links, indent=1, ensure_ascii=False))
    new.replace(path)


def upload(args):
    folders = {f.name.split("-")[0]: f for f in args.folder.iterdir() if (f / "youtube.json").exists()}
    if bool(args.lessons) == args.all:
        sys.exit("Name the lessons to upload, or give --all.")
    wanted = args.lessons or sorted(folders, key=lambda n: tuple(map(int, n.split("."))))
    if unknown := [n for n in wanted if n not in folders]:
        sys.exit(f"No finished folder for {', '.join(unknown)}")
    channel = Channel()
    there, done = channel.lessons(), 0
    for number in wanted:
        folder = folders[number]
        links_file = folder / "links.json"
        links = json.loads(links_file.read_text()) if links_file.exists() else {}
        if links.get("youtube"):
            continue
        if number in there:
            print(f"{number} is already on the channel")
            if not args.dry_run:
                save(links_file, {**links, "youtube": f"https://youtu.be/{there[number]}"})
            continue
        if done == args.limit:
            break
        details = json.loads((folder / "youtube.json").read_text())
        video = folder / f"{folder.name}.mp4"
        done += 1
        if args.dry_run:
            print(f"{number} would go up as {args.privacy}: {details['title']} ({video.stat().st_size / 1e6:.1f} MB)")
            continue
        video_id = channel.upload(video, details, args.privacy)
        save(links_file, {**links, "youtube": f"https://youtu.be/{video_id}"})
        problem = channel.thumbnail(video_id, folder / "thumbnail.png")
        print(f"{number} https://youtu.be/{video_id}" + (f" (thumbnail refused: {problem})" if problem else ""), flush=True)
    print(f"{done} {'to upload' if args.dry_run else 'uploaded'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Upload finished lessons to YouTube.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("signin")
    up = commands.add_parser("upload")
    up.add_argument("folder", type=Path)
    up.add_argument("lessons", nargs="*")
    up.add_argument("--all", action="store_true")
    # YouTube makes a video public when it isn't told, so this has no default.
    up.add_argument("--privacy", required=True, choices=["private", "unlisted", "public"])
    up.add_argument("--limit", type=int, default=90, help="YouTube allows 100 a day (default 90)")
    up.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    signin() if args.command == "signin" else upload(args)

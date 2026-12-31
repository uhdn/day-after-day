import datetime as dt, json, os, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

API = "https://graph.facebook.com/v21.0"
IG_USER_ID = "17841441351577620"
TOKEN = os.environ["IG_TOKEN"].strip()
date = os.environ.get("DATE") or str(dt.datetime.now(ZoneInfo("America/Toronto")).date())
PUBLIER = os.environ.get("PUBLIER", "true") == "true"

# --- Diagnostic temporaire IG_TOKEN ---
print(f"Diag IG_TOKEN : len={len(TOKEN)} prefix={TOKEN[:5]!r}")
diag_url = f"{API}/{IG_USER_ID}?{urllib.parse.urlencode({'fields': 'id,username', 'access_token': TOKEN})}"
try:
    with urllib.request.urlopen(diag_url, timeout=30) as r:
        print("Diag IG_USER OK :", r.read().decode()[:300])
except urllib.error.HTTPError as e:
    print("Diag IG_USER ERR :", e.code, e.read().decode()[:300])
# --------------------------------------

def appel(chemin, post=False, **p):
    q = urllib.parse.urlencode({**p, "access_token": TOKEN})
    req = urllib.request.Request(f"{API}/{chemin}", data=q.encode()) if post else f"{API}/{chemin}?{q}"
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Erreur Instagram : {e.read().decode()}")

def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout.strip()

def sauver(fichiers, message):
    git("add", *fichiers)
    if git("status", "--porcelain", "--untracked-files=no"):
        git("commit", "-m", message)
        git("push")

moi = appel(IG_USER_ID, fields="id,username")
print("Compte :", moi.get("username", IG_USER_ID))
subprocess.run([sys.executable, "day_after_day.py", date], check=True)
if not PUBLIER:
    sys.exit(0)
if date < "2027-01-01":
    sys.exit("Publication refusée avant le 1er janvier 2027.")

sauver([f"{date}_post.jpg", f"{date}_story.jpg"], f"images {date}")
base = f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/{git('rev-parse', 'HEAD')}"
legende = Path(f"{date}_description.txt").read_text(encoding="utf-8")

for genre, extra in (("post", {"caption": legende}), ("story", {"media_type": "STORIES"})):
    fait = Path(f"{date}_{genre}.ok")
    if fait.exists():
        print(genre, "déjà publié")
        continue
    cid = appel(f"{IG_USER_ID}/media", True, image_url=f"{base}/{date}_{genre}.jpg", **extra)["id"]
    for _ in range(30):
        statut = appel(cid, fields="status_code")["status_code"]
        if statut != "IN_PROGRESS":
            break
        time.sleep(5)
    if statut != "FINISHED":
        sys.exit(f"{genre} : statut {statut}")
    appel(f"{IG_USER_ID}/media_publish", True, creation_id=cid)
    fait.touch()
    sauver([str(fait)], f"{genre} publié {date}")
    print(genre, "publié")

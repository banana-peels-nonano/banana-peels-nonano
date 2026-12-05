"""Rewrite the git log block in README.md from my latest commits, and stamp the footer with this month."""
import datetime, json, os, re, urllib.request

USER = os.environ.get("GH_USER", "banana-peels-nonano")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ROWS = 7
HOME_ROWS = 2
SKIP_REPOS = set()
NOISE = re.compile(r"^(merge|wip|typo|chore|bump|docs\b|initial commit$)|readme|line endings|\.gitignore", re.I)
ALIASES = {USER: "~", "IIMB_DPI": "mirror", "perplexed_backend": "perplexed", "atrium": "charter-house"}
START, END = "<!-- gitlog:start -->", "<!-- gitlog:end -->"


def get(path):
    req = urllib.request.Request(f"https://api.github.com{path}",
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "gitlog"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def latest(repo, n=1):
    hits = []
    for c in get(f"/repos/{USER}/{repo}/commits?author={USER}&per_page=40"):
        subject = c["commit"]["message"].splitlines()[0].strip()
        if not NOISE.search(subject):
            hits.append((c["commit"]["author"]["date"], c["sha"][:7], ALIASES.get(repo, repo).lower(), subject))
            if len(hits) == n:
                break
    return hits


# this repository's own commits always get HOME_ROWS lines; every other repository gets its latest one
home = latest(USER, HOME_ROWS)
others = []
for r in get(f"/users/{USER}/repos?type=owner&sort=pushed&per_page=100"):
    if r["fork"] or r["private"] or r["name"] in SKIP_REPOS or r["name"] == USER:
        continue
    others += latest(r["name"])
others.sort(reverse=True)
rows = sorted(home + others[:ROWS - len(home)], reverse=True)

width = max(len(r[2]) for r in rows)
lines = []
for date, sha, repo, subject in rows:
    if len(subject) > 56:
        subject = subject[:55].rstrip() + "…"
    lines.append(f"{sha}  {date[:10]}  {repo.ljust(width)}  {subject}")
block = f"{START}\n```text\n" + "\n".join(lines) + f"\n```\n{END}"

readme = open("README.md", encoding="utf-8").read()
new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, readme, flags=re.S)
stamp = datetime.date.today().strftime("%B %Y")
new = re.sub(r"last updated [A-Z][a-z]+ \d{4}", f"last updated {stamp}", new)
if new != readme:
    open("README.md", "w", encoding="utf-8").write(new)
    print("README updated")
else:
    print("no change")

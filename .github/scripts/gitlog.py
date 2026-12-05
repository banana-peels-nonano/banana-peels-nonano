"""Rewrite the git log block in README.md from the latest commits in my public repositories."""
import json, os, re, urllib.request

USER = os.environ.get("GH_USER", "banana-peels-nonano")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ROWS = 7
SKIP_REPOS = {USER}
NOISE = re.compile(r"^(merge|wip|typo|chore|bump|docs\b|initial commit$)|readme|line endings|\.gitignore", re.I)
ALIASES = {"IIMB_DPI": "mirror", "perplexed_backend": "perplexed", "atrium": "charter-house"}
START, END = "<!-- gitlog:start -->", "<!-- gitlog:end -->"


def get(path):
    req = urllib.request.Request(f"https://api.github.com{path}",
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "gitlog"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def latest(repo):
    for c in get(f"/repos/{USER}/{repo}/commits?author={USER}&per_page=40"):
        subject = c["commit"]["message"].splitlines()[0].strip()
        if not NOISE.search(subject):
            return c["sha"][:7], c["commit"]["author"]["date"][:10], subject
    return None


rows = []
for r in get(f"/users/{USER}/repos?type=owner&sort=pushed&per_page=100"):
    if r["fork"] or r["private"] or r["name"] in SKIP_REPOS:
        continue
    hit = latest(r["name"])
    if hit:
        rows.append((hit[1], hit[0], ALIASES.get(r["name"], r["name"]).lower(), hit[2]))
rows.sort(reverse=True)

width = max(len(r[2]) for r in rows[:ROWS])
lines = []
for date, sha, repo, subject in rows[:ROWS]:
    if len(subject) > 56:
        subject = subject[:55].rstrip() + "…"
    lines.append(f"{sha}  {date}  {repo.ljust(width)}  {subject}")
block = f"{START}\n```text\n" + "\n".join(lines) + f"\n```\n{END}"

readme = open("README.md", encoding="utf-8").read()
new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, readme, flags=re.S)
if new != readme:
    open("README.md", "w", encoding="utf-8").write(new)
    print("README updated")
else:
    print("no change")

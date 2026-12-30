"""Build a privacy-preserving summary of course check-ins for the public dashboard.

Individual check-in Issues remain in GitHub and may be public. This script
uses names only in memory to count distinct learners; it never writes names,
class codes, notes, lesson lists, or issue URLs to the published JSON.
"""
import json
import os
import re
import sys
import tempfile
import urllib.error
import urllib.request
from datetime import datetime, timezone

REPO = os.environ.get("GITHUB_REPOSITORY", "")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "roster-data.json")
NAME_RE = re.compile(r"^\\*\\*Name:\\*\\*\\s*(.+)$", re.MULTILINE)
PROGRESS_RE = re.compile(r"^\\*\\*Progress:\\*\\*\\s*(\\d+)\\s*of\\s*8\\b", re.MULTILINE)


def api_get(path):
    if not TOKEN:
        raise RuntimeError("GITHUB_TOKEN is required to read class check-ins")
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Authorization": "Bearer " + TOKEN,
        "Accept": "application/vnd.github+json",
        "User-Agent": "global-warming-explorer-dashboard",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    with urllib.request.urlopen(req, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_all_issues():
    """Fetch every issue page; fail rather than publish a misleading partial count."""
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", REPO):
        raise RuntimeError("GITHUB_REPOSITORY must be an owner/repository value")
    issues = []
    for page in range(1, 21):
        data = api_get("/repos/%s/issues?state=all&per_page=100&page=%d" % (REPO, page))
        if not isinstance(data, list):
            raise RuntimeError("GitHub returned an unexpected issues response")
        issues.extend(data)
        if len(data) < 100:
            return issues
    raise RuntimeError("Issue pagination reached the 2,000-item safety limit")


def parse_checkin(issue):
    """Return only minimal in-memory fields needed for aggregate counts."""
    if issue.get("pull_request") or not (issue.get("title") or "").strip().lower().startswith("check-in"):
        return None
    body = issue.get("body") or ""
    name_match = NAME_RE.search(body)
    progress_match = PROGRESS_RE.search(body)
    if not name_match or not name_match.group(1).strip():
        return None
    progress = int(progress_match.group(1)) if progress_match else 0
    if not 0 <= progress <= 8:
        return None
    return {"identity": name_match.group(1).strip().casefold(), "progress": progress}


def summarize_checkins(checkins):
    """Return aggregate values only; never include learner identifiers."""
    best_progress = {}
    for item in checkins:
        identity = item["identity"]
        best_progress[identity] = max(best_progress.get(identity, 0), item["progress"])
    total_students = len(best_progress)
    values = list(best_progress.values())
    return {
        "schema_version": 2,
        "total_checkins": len(checkins),
        "total_students": total_students,
        "average_progress": round(sum(values) / total_students, 2) if total_students else 0,
        "completed_students": sum(1 for value in values if value >= 8),
    }


def write_summary(summary):
    """Atomically replace the JSON file so an interrupted write cannot corrupt it."""
    output = {"generated_at": datetime.now(timezone.utc).isoformat(), "repo": REPO, **summary}
    directory = os.path.dirname(OUT_PATH)
    fd, temp_path = tempfile.mkstemp(prefix=".roster-", suffix=".json", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(output, handle, indent=2)
            handle.write("\\n")
        os.replace(temp_path, OUT_PATH)
    finally:
        if os.path.exists(temp_path):
            os.unlink(temp_path)


def main():
    try:
        issues = fetch_all_issues()
        checkins = [item for issue in issues if (item := parse_checkin(issue))]
        summary = summarize_checkins(checkins)
        write_summary(summary)
    except (RuntimeError, ValueError, urllib.error.URLError, json.JSONDecodeError) as exc:
        print("Could not safely refresh the class summary: %s" % exc, file=sys.stderr)
        sys.exit(1)
    print("Wrote aggregate class summary: %(total_students)s learners, %(total_checkins)s check-ins" % summary)


if __name__ == "__main__":
    main()

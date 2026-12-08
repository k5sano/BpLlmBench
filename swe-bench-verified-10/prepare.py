import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
for row in json.loads((root / "cases.json").read_text(encoding="utf-8")):
    path = root / "work" / row["instance_id"]
    path.mkdir(parents=True, exist_ok=True)

    def git(*args, check=True):
        return subprocess.run(["git", "-C", str(path), *args], capture_output=True, text=True, check=check)

    git("init", "--quiet")
    head = git("rev-parse", "--verify", "HEAD", check=False)
    if head.returncode:
        git("fetch", "--quiet", "--no-tags", "--depth=1", "https://github.com/" + row["repo"], row["base_commit"])
        git("checkout", "--quiet", "--detach", "FETCH_HEAD")
    if git("rev-parse", "HEAD").stdout.strip() != row["base_commit"] or git("status", "--porcelain").stdout.strip():
        raise RuntimeError(f"Expected a clean checkout of {row['base_commit']}: {path}")
    print(row["instance_id"], flush=True)

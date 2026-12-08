import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
rows = []
for case in json.loads((root / "cases.json").read_text(encoding="utf-8")):
    ident = case["instance_id"]
    path = root / "work" / ident
    git = ["git", "-C", str(path)]
    head = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()
    if head != case["base_commit"]:
        raise RuntimeError(f"Unexpected commit for {ident}: {head}")
    diff = subprocess.check_output([*git, "diff", "--binary", "HEAD"]).decode("utf-8")
    rows.append(dict(instance_id=ident, model_name_or_path="mac-codex", model_patch=diff))
(root / "predictions.jsonl").write_text("".join(json.dumps(row) + chr(10) for row in rows), encoding="utf-8")

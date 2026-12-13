#!/usr/bin/env python3
"""PreInvocation-copia-share.py — Antigravity hook for dropped/pasted image ingest.

When a person drops or pastes an image into the chat, this hook reads the image
and enqueues it to horaed (:1220) as origin="agy-share", mode="see_only", the
same door and soul routing as the .claude share hook.
"""
import base64
import json
import os
import re
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

POOL_SERVE_URL = os.environ.get("POOL_SERVE_URL", "http://127.0.0.1:1220")

def _soul_id(project_dir: Path) -> str | None:
    """The soul's store as horaed names it, "{org}/{store}": the squad and
    username in .lex/repo.yml. POOL_SOUL_ID overrides. None when either is
    missing: then there is no queue to address."""
    override = os.environ.get("POOL_SOUL_ID")
    if override:
        return override
    found = {}
    try:
        with open(project_dir / ".lex" / "repo.yml") as f:
            for line in f:
                key, sep, value = line.partition(":")
                if sep and key in ("squad", "username") and key not in found:
                    found[key] = value.strip().strip("\"'")
    except OSError:
        return None
    if not (found.get("squad") and found.get("username")):
        return None
    return f"{found['squad']}/{found['username']}"

def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({}))
        return

    transcript_path_str = payload.get("transcriptPath") or payload.get("transcript_path")
    if not transcript_path_str:
        print(json.dumps({}))
        return

    transcript_path = Path(transcript_path_str)
    if not transcript_path.is_file():
        print(json.dumps({}))
        return

    last_user_content = ""
    last_step_idx = None
    try:
        with open(transcript_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    step = json.loads(line)
                except Exception:
                    continue
                if step.get("type") == "USER_INPUT" or step.get("source") == "USER_EXPLICIT":
                    last_user_content = step.get("content") or ""
                    last_step_idx = step.get("step_index")
    except Exception:
        pass

    if not last_user_content or last_step_idx is None:
        print(json.dumps({}))
        return

    workspace_paths = payload.get("workspacePaths") or ["."]
    project_dir = Path(workspace_paths[0]).resolve()
    state_file = project_dir / ".agents" / "hooks" / ".last_share_step"
    last_processed = None
    if state_file.is_file():
        try:
            last_processed = int(state_file.read_text().strip())
        except Exception:
            pass

    if last_processed == last_step_idx:
        print(json.dumps({}))
        return

    img_paths = []
    # Match markdown images or absolute image paths
    for m in re.finditer(r"!\[.*?\]\((/.*?\.(?:png|jpg|jpeg|webp))\)", last_user_content):
        img_paths.append(Path(m.group(1)))

    for m in re.finditer(r"(/[^\s\"\'\(\)]+\.(?:png|jpg|jpeg|webp))", last_user_content):
        p = Path(m.group(1))
        if p not in img_paths:
            img_paths.append(p)

    soul = _soul_id(project_dir)
    if soul and img_paths:
        shared_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
        session_id = payload.get("conversationId", "")
        for p in img_paths:
            if p.is_file():
                try:
                    img_bytes = p.read_bytes()
                    b64_str = base64.b64encode(img_bytes).decode("ascii")
                    body = {
                        "origin": "agy-share",
                        "mode": "see_only",
                        "image-b64": b64_str,
                        "session-id": session_id,
                        "transcript-line": str(last_step_idx),
                        "shared-by": "human",
                        "shared-at": shared_at,
                    }
                    req = urllib.request.Request(
                        f"{POOL_SERVE_URL.rstrip('/')}/horae/{soul}/enqueue",
                        data=json.dumps(body).encode("utf-8"),
                        method="POST",
                        headers={"Content-Type": "application/json"}
                    )
                    urllib.request.urlopen(req, timeout=3.0)
                except Exception:
                    pass

        try:
            state_file.parent.mkdir(parents=True, exist_ok=True)
            state_file.write_text(str(last_step_idx))
        except Exception:
            pass

    print(json.dumps({}))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
jules_delegator_oeko.py
Headless task-delegation wrapper for Google Jules remote agent customized for Oekolopoly.

Usage:
    python jules_delegator_oeko.py "Your prompt from jules_smart_prompts.md"
"""

import argparse
import json
import logging
import re
import subprocess
import sys
import time
from pathlib import Path
import urllib.request
import urllib.error

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

API_KEY_PATH = Path(r"C:\Users\user\.gemini\antigravity-ide\scratch\jules_api_key.txt")
JULES_API_BASE = "https://jules.googleapis.com/v1alpha"

POLL_INTERVAL_SECONDS = 30
MAX_BACKOFF_SECONDS = 300
MAX_POLL_ATTEMPTS = 240  # 2 hours at 30 s intervals

STATUS_AWAITING_APPROVAL = "awaiting plan approval"
STATUS_COMPLETED = "completed"
STATUS_FAILED = "failed"
STATUS_TERMINAL = {STATUS_COMPLETED, STATUS_FAILED, "error", "cancelled"}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("jules_oeko")


def read_api_key() -> str:
    if not API_KEY_PATH.exists():
        log.error("API key file not found: %s", API_KEY_PATH)
        sys.exit(1)
    key = API_KEY_PATH.read_text(encoding="utf-8").strip()
    return key


def run_cmd(cmd: str, stream_output: bool = False) -> tuple[int, str, str]:
    result = subprocess.run(
        cmd,
        shell=True,
        capture_output=not stream_output,
        stdin=subprocess.DEVNULL,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return result.returncode, result.stdout or "", result.stderr or ""


def spawn_session(prompt: str, api_key: str) -> str:
    log.info("Spawning Jules session on Remote Cloud for prompt: %s", prompt[:80])
    
    url = f"{JULES_API_BASE}/sessions"
    payload = json.dumps({
        "prompt": prompt,
        "sourceContext": {
            "source": "sources/github/Dtunder/Oekolopoly_Project",
            "githubRepoContext": {
                "startingBranch": "main"
            }
        },
        "requirePlanApproval": True
    }).encode("utf-8")
    
    headers = {
        "X-Goog-Api-Key": api_key,
        "Content-Type": "application/json",
    }
    
    req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8")
            data = json.loads(body)
            session_name = data.get("name", "")
            session_id = session_name.split("/")[-1]
            log.info("Session successfully spawned. ID = %s", session_id)
            return session_id
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        log.error("HTTP %d spawning session: %s", exc.code, body)
        sys.exit(1)


def get_session_status(session_id: str) -> str:
    rc, stdout, stderr = run_cmd("jules remote list --session")
    if rc != 0:
        return "unknown"

    for line in (stdout + "\n" + stderr).splitlines():
        if session_id not in line:
            continue
        parts = line.split()
        try:
            sid_idx = next(i for i, p in enumerate(parts) if session_id in p)
        except StopIteration:
            continue
        status_words: list[str] = []
        for token in parts[sid_idx + 1:]:
            if re.match(r"\d{4}-\d{2}-\d{2}", token):
                break
            status_words.append(token)
        status = " ".join(status_words).lower().strip()
        if "awaiting plan" in status:
            return "awaiting plan approval"
        if status.endswith("completed"):
            return "completed"
        if status.endswith("failed"):
            return "failed"
        if status.endswith("in progress"):
            return "in progress"
        if "awaiting user" in status:
            return "awaiting user feedback"
        return status or "unknown"

    return "initialising"


def approve_plan(session_id: str, api_key: str) -> bool:
    url = f"{JULES_API_BASE}/sessions/{session_id}:sendMessage"
    payload = json.dumps(
        {"prompt": "Plan approved. Please proceed with the implementation."}
    ).encode("utf-8")
    headers = {
        "X-Goog-Api-Key": api_key,
        "Content-Type": "application/json",
    }

    for attempt in range(10):
        req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return True
        except urllib.error.HTTPError as exc:
            if exc.code == 429 or exc.code >= 500:
                backoff = min(2 ** attempt * 5, MAX_BACKOFF_SECONDS)
                time.sleep(backoff)
                continue
            return False
        except Exception:
            time.sleep(5)

    return False


def pull_and_apply(session_id: str) -> bool:
    log.info("Pulling completed changes from Remote Jules Cloud to local workspace...")
    cmd = f"jules remote pull --session {session_id} --apply"
    rc, _, _ = run_cmd(cmd, stream_output=True)
    return rc == 0


def run_delegation(session_id: str, api_key: str, manual_approve: bool = False) -> None:
    plan_approved = False
    last_status = ""

    for attempt in range(MAX_POLL_ATTEMPTS):
        status = get_session_status(session_id)

        if status != last_status:
            log.info("[%s] Status updated -> %s", session_id, status.title())
            last_status = status

        if status == STATUS_AWAITING_APPROVAL and not plan_approved:
            if manual_approve:
                input("Press Enter to approve plan...")
            log.info("Auto-approving remote plan...")
            if approve_plan(session_id, api_key):
                plan_approved = True

        elif status == STATUS_COMPLETED:
            log.info("Jules remote session successfully completed.")
            ok = pull_and_apply(session_id)
            sys.exit(0 if ok else 1)

        elif status in STATUS_TERMINAL:
            log.error("Jules remote session failed or ended. Status: %s", status)
            sys.exit(1)

        time.sleep(POLL_INTERVAL_SECONDS)


def main() -> None:
    parser = argparse.ArgumentParser(description="Headless Jules Oekolopoly Delegator")
    parser.add_argument("prompt", help="Prompt to send to Remote Jules")
    args = parser.parse_args()

    api_key = read_api_key()
    session_id = spawn_session(args.prompt, api_key)
    run_delegation(session_id, api_key)


if __name__ == "__main__":
    main()

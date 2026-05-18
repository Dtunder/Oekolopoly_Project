"""
AUTO_REGULATOR.PY — Adaptive Training Controller for Oekolopoly
================================================================
This script manages training autonomously. It:
  1. Starts the training script as a subprocess.
  2. Monitors survival_records.txt for new records every 5 minutes.
  3. If no new record is set for 25 minutes (STALL), it:
       - Kills the current training.
       - Escalates the reward pressure (4 levels available).
       - Restarts training fresh.
  4. Stops when the model survives 30 years.

Run this script INSTEAD of train_ultimate_champion.py.
It manages everything automatically.
"""

import subprocess
import sys
import os
import time
import re
from datetime import datetime

# ─── PATHS ────────────────────────────────────────────────────────────────────
SCRIPTS_DIR     = r"G:\Meine Ablage\Oekolopoly_Project\scripts"
RESULTS_DIR     = r"G:\Meine Ablage\Oekolopoly_Project\results"
SURVIVAL_LOG    = os.path.join(RESULTS_DIR, "survival_records.txt")
REG_LOG         = os.path.join(RESULTS_DIR, "regulator_log.txt")
TRAINING_SCRIPT = os.path.join(SCRIPTS_DIR, "train_ultimate_champion.py")
WRAPPER         = os.path.join(SCRIPTS_DIR, "swarm_optimization_v1.py")

# --- TUNING ---
TARGET_YEARS       = 30
CHECK_INTERVAL_SEC = 5 * 60   # Check every 5 minutes
STALL_SECONDS      = 20 * 60  # Reduced to 20 minutes for faster iteration

# --- ESCALATION LADDER ---
ESCALATION_LADDER = [
    (15.0,  3.0,  17, 37),   # Level 0 — Slightly more aggressive start
    (25.0,  6.0,  15, 35),   # Level 1
    (40.0,  10.0, 13, 32),   # Level 2
    (60.0,  20.0, 10, 28),   # Level 3 — Extreme pressure
]


# ──────────────────────────────────────────────────────────────────────────────

def log(msg: str):
    ts   = datetime.now().strftime("%H:%M:%S")
    line = f"[REGULATOR {ts}] {msg}"
    print(line, flush=True)
    with open(REG_LOG, "a") as f:
        f.write(line + "\n")


def get_record_state():
    """Returns (line_count, best_survival_years).
    line_count is used to detect any new record (even a small one)."""
    if not os.path.exists(SURVIVAL_LOG):
        return 0, 0
    try:
        with open(SURVIVAL_LOG, "r") as f:
            lines = f.readlines()
    except Exception:
        return 0, 0

    valid = [l for l in lines if "years survived" in l]
    count = len(valid)
    best  = 0
    for line in valid:
        m = re.search(r"(\d+) years survived", line)
        if m:
            best = max(best, int(m.group(1)))
    return count, best


def apply_escalation(level: int):
    """Rewrite the reward section of swarm_optimization_v1.py to escalate pressure."""
    edu_rw, pop_pen, pop_thresh, pop_pop_thresh = ESCALATION_LADDER[level]

    with open(WRAPPER, "r") as f:
        content = f.read()

    # 1. Education unlock reward
    content = re.sub(
        r"custom_reward \+= ([\d.]+)\s+# MASSIVE bonus for reaching the 'Policy Unlock'",
        f"custom_reward += {edu_rw}   # MASSIVE bonus for reaching the 'Policy Unlock'",
        content
    )

    # 2. PopGrowth penalty multiplier
    content = re.sub(
        r"custom_reward -= \(pop_growth - 17\) \* ([\d.]+)",
        f"custom_reward -= (pop_growth - 17) * {pop_pen}",
        content
    )

    # 3. PopGrowth trigger threshold
    content = re.sub(
        r"if pop_growth >= (\d+):",
        f"if pop_growth >= {pop_thresh}:",
        content
    )

    # 4. Population danger threshold
    content = re.sub(
        r"if population >= (\d+):",
        f"if population >= {pop_pop_thresh}:",
        content
    )

    with open(WRAPPER, "w") as f:
        f.write(content)

    log(f"--- Applied level {level}: edu_reward={edu_rw}, "
        f"pop_penalty={pop_pen}, pop_thresh={pop_thresh}, "
        f"pop_pop_thresh={pop_pop_thresh}")



def start_training():
    """Spawn the training script as a subprocess."""
    p = subprocess.Popen(
        [sys.executable, TRAINING_SCRIPT],
        cwd=SCRIPTS_DIR
    )
    log(f"Training started (PID: {p.pid})")
    return p


def kill_training(p):
    """Gracefully terminate the training process."""
    if p is None or p.poll() is not None:
        return
    log(f"Terminating training process (PID: {p.pid})...")
    p.terminate()
    time.sleep(3)
    if p.poll() is None:
        p.kill()
    log("Training process killed.")


# ─── MAIN LOOP ─────────────────────────────────────────────────────────────────

def run():
    log("=" * 60)
    log("AUTO REGULATOR — STARTING")
    log(f"  Target         : {TARGET_YEARS} years survived")
    log(f"  Check interval : {CHECK_INTERVAL_SEC // 60} minutes")
    log(f"  Stall threshold: {STALL_SECONDS // 60} minutes without new record")
    log(f"  Escalation levels available: {len(ESCALATION_LADDER)}")
    log("=" * 60)

    escalation_level      = 0

    process               = start_training()
    baseline_count, _     = get_record_state()   # records that exist BEFORE this run
    last_check_count      = baseline_count
    last_improvement_time = time.time()

    while True:
        time.sleep(CHECK_INTERVAL_SEC)

        # ── Is training still alive? ──────────────────────────────────────────
        if process.poll() is not None:
            exit_code = process.poll()
            if exit_code == 0:
                log("Training script finished normally.")
            else:
                log(f"Training crashed (exit code {exit_code}). Restarting...")
            _, final_best = get_record_state()
            if final_best >= TARGET_YEARS:
                log(f"SUCCESS! {final_best} years survived. Mission complete!")
                break
            # Restart
            escalation_level = min(escalation_level + 1, len(ESCALATION_LADDER) - 1)
            apply_escalation(escalation_level)
            process = start_training()
            baseline_count, _ = get_record_state()
            last_improvement_time = time.time()
            continue

        # -- Read current records --
        current_count, current_best = get_record_state()
        new_records_this_run = current_count - baseline_count

        log(f"Status | Best: {current_best} yrs | "
            f"New records this run: {new_records_this_run} | "
            f"Escalation: {escalation_level}/{len(ESCALATION_LADDER)-1}")

        # -- VICTORY --
        if current_best >= TARGET_YEARS:
            log(f"TARGET REACHED! The model survived {current_best} years!")
            log("Letting training complete naturally to save the best weights...")
            process.wait()
            log("30-YEAR CHAMPION SAVED. THE MISSION IS ACCOMPLISHED.")
            break

        # -- IMPROVEMENT? --
        if current_count > last_check_count:
            # NEW records found since the LAST 5-minute check
            log(f"Progress! {current_count - last_check_count} new records detected. Best so far: {current_best} years.")
            last_improvement_time = time.time()
        
        last_check_count = current_count

        # -- STALL CHECK --
        stall_duration = time.time() - last_improvement_time
        if stall_duration >= STALL_SECONDS:
            escalation_level = min(escalation_level + 1, len(ESCALATION_LADDER) - 1)
            log(f"STALL detected ({stall_duration / 60:.0f} min without new record)!")
            log(f"ESCALATING to level {escalation_level}...")
            kill_training(process)
            apply_escalation(escalation_level)
            process = start_training()
            baseline_count, _     = get_record_state()
            last_improvement_time = time.time()

            if escalation_level == len(ESCALATION_LADDER) - 1:
                log("Maximum escalation level reached. Holding at max pressure.")
        else:
            log(f"   Time since last new record: {stall_duration / 60:.1f} / "
                f"{STALL_SECONDS / 60:.0f} minutes")



if __name__ == "__main__":
    run()

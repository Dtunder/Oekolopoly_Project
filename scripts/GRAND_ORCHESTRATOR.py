import time
import subprocess
import os
import sys

# Use relative paths to ensure "World Class" portability
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
LOG_PATH = os.path.join(PROJECT_ROOT, "results", "orchestrator_log.txt")

def log(msg):
    print(msg)
    with open(LOG_PATH, "a") as f:
        f.write(msg + "\n")

def run_script(script_path):
    log(f"\n>>> EXECUTING: {script_path}")
    # BUG FIX: Set cwd to the scripts/ directory so that
    # 'from swarm_optimization_v1 import ...' works regardless
    # of where the user launched the Orchestrator from.
    # Use the detected SCRIPT_DIR
    scripts_dir = SCRIPT_DIR
    process = subprocess.Popen(
        [sys.executable, script_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        cwd=scripts_dir
    )
    for line in process.stdout:
        print(line, end="")
    process.wait()

    # BUG FIX: Check if a script FAILED and log it, rather than blindly continuing
    if process.returncode != 0:
        log(f"ERROR: {script_path} exited with code {process.returncode}. Stopping pipeline.")
        sys.exit(1)

    log(f"SUCCESS: {script_path} completed.")
    return process.returncode

def orchestrate():
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    log("--- SWARM GRAND ORCHESTRATOR ACTIVE ---")
    log("Waiting for Phase 1 (Ultimate Champion) to finish...")

    # 1. Wait for Phase 1 model file (Relative to Project Root)
    # Note: Updated for the new Antigravity project structure
    target_model = os.path.join(PROJECT_ROOT, "oekolopoly_v2", "trained_agents", "oekolopoly_ULTIMATE_champion_2m.zip")
    wait_minutes = 0
    while not os.path.exists(target_model):
        time.sleep(60)
        wait_minutes += 1
        if wait_minutes % 5 == 0:
            log(f"Still waiting for Phase 1... ({wait_minutes} minutes elapsed)")

    log("Phase 1 model detected! Starting Phase 2 (Chaos Gauntlet)...")
    run_script(os.path.join(SCRIPT_DIR, "phase2_chaos_gauntlet.py"))

    log("Phase 2 Complete. Starting Phase 3A (Data Collection)...")
    run_script(os.path.join(SCRIPT_DIR, "phase3a_collect_trajectories.py"))

    log("Phase 3A Complete. Starting Phase 3B (Transformer Training)...")
    run_script(os.path.join(SCRIPT_DIR, "phase3b_train_transformer.py"))

    log("\n--- SESSION 1 COMPLETE: PHASES 1, 2, AND 3 FINISHED. ---")
    log("The Phase 4 God-Brain and Phase 5 XAI will be run in your next session.")
    log(f"Results are in: {os.path.join(PROJECT_ROOT, 'results')}")

if __name__ == "__main__":
    orchestrate()

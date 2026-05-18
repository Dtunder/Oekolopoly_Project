"""
CYBERNETIC_MASTER.py — Autonomous Self-Correcting AI Training Loop
===================================================================

This single script REPLACES the old Regulator + Orchestrator combo.

Architecture (runs forever until 30 years is achieved):

  [CYBERNETIC MASTER]
       |
       |-- (1) TRAINER AGENT: Runs train_ultimate_champion.py as subprocess
       |-- (2) OBSERVER AGENT: Reads survival_records.txt every 5 min
       |-- (3) ANALYST AGENT: Diagnoses WHY the agent is dying (root cause)
       |-- (4) WRITER AGENT: Surgically rewrites swarm_optimization_v1.py
       |-- (5) RESTARTER: Kills old trainer, applies fixes, launches new one
       |
       +-- Loop repeats autonomously. No human needed.

Diagnostic Logic (Research-Backed):
  - Die at Year 1-5  -> INIT CRISIS: Reduce penalties, soften everything
  - Die at Year 6-8  -> POPULATION TRAP: Tighten pop_growth tolerance
  - Die at Year 9-12 -> EDUCATION STALL: Increase education reward
  - Die at Year 13-20-> LATE COLLAPSE: Strengthen Stability Corridor
  - Die at Year 21+  -> ENDGAME: Exponential survival bonuses
"""

import subprocess
import sys
import os
import re
import time
import json
from datetime import datetime

# ──────────────────────────────────────────────────────────────────────────────
# PATHS
# ──────────────────────────────────────────────────────────────────────────────
SCRIPTS_DIR     = r"G:\Meine Ablage\Oekolopoly_Project\scripts"
RESULTS_DIR     = r"G:\Meine Ablage\Oekolopoly_Project\results"
SURVIVAL_LOG    = os.path.join(RESULTS_DIR, "survival_records.txt")
MASTER_LOG      = os.path.join(RESULTS_DIR, "CYBERNETIC_MASTER_LOG.txt")
WRAPPER_PATH    = os.path.join(SCRIPTS_DIR, "swarm_optimization_v1.py")
TRAINING_SCRIPT = os.path.join(SCRIPTS_DIR, "train_ultimate_champion.py")
STATE_FILE      = os.path.join(RESULTS_DIR, "cybernetic_state.json")

TARGET_YEARS      = 30
CHECK_INTERVAL    = 5 * 60   # 5 minutes
STALL_THRESHOLD   = 25 * 60  # 25 minutes without new record triggers analysis

# ──────────────────────────────────────────────────────────────────────────────
# AGENT 1: LOGGER
# ──────────────────────────────────────────────────────────────────────────────
def log(msg, level="INFO"):
    ts   = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] [{level}] {msg}"
    print(line, flush=True)
    with open(MASTER_LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")

# ──────────────────────────────────────────────────────────────────────────────
# AGENT 2: OBSERVER — reads survival records
# ──────────────────────────────────────────────────────────────────────────────
def observe():
    """Returns (total_record_count, best_years_survived)"""
    if not os.path.exists(SURVIVAL_LOG):
        return 0, 0
    with open(SURVIVAL_LOG, "r") as f:
        lines = f.readlines()
    best = 0
    count = 0
    for line in lines:
        m = re.search(r"(\d+) years survived", line)
        if m:
            count += 1
            best = max(best, int(m.group(1)))
    return count, best

# ──────────────────────────────────────────────────────────────────────────────
# AGENT 3: ANALYST — diagnoses WHY and WHAT to change
# ──────────────────────────────────────────────────────────────────────────────
def analyse(best_years, cycle):
    """
    Diagnoses the root cause of failure based on the best survival year.
    Returns a dict of parameter updates and a human-readable diagnosis.
    Research-backed heuristics from Vester's Ecopolicy systems theory.
    """
    log(f"ANALYST: Diagnosing failure at Year {best_years}, Cycle {cycle}...", "ANALYST")

    if best_years <= 5:
        diagnosis = "INIT CRISIS — Agent dying immediately. Reward signal too noisy or penalties too harsh."
        params = {
            "base_reward": 2.0,
            "edu_goal": 21,
            "edu_pre_bonus_divisor": 3.0,
            "edu_unlock_bonus": 200.0,
            "enlightenment_bonus": 15.0,
            "pop_growth_threshold": 20,
            "pop_growth_penalty": 5.0,
            "tolerance_divisor": 15.0,
            "population_threshold": 40,
            "population_penalty": 2.0,
            "balance_low": 8,
            "balance_high": 25,
            "balance_bonus": 1.0,
            "collapse_threshold": 3,
            "collapse_penalty": 10.0,
            "overheat_threshold": 27,
            "overheat_penalty": 2.0,
            "survival_exp_start": 15,
            "death_penalty_base": 50,
            "death_penalty_per_year": 5,
            "victory_bonus": 5000.0,
        }

    elif best_years <= 8:
        diagnosis = "POPULATION TRAP — Agent cannot contain growth before Education Unlock. Increase tolerance of early pop growth."
        params = {
            "base_reward": 1.5,
            "edu_goal": 21,
            "edu_pre_bonus_divisor": 4.0,
            "edu_unlock_bonus": 150.0,
            "enlightenment_bonus": 10.0,
            "pop_growth_threshold": 17,
            "pop_growth_penalty": 10.0,
            "tolerance_divisor": 10.0,
            "population_threshold": 38,
            "population_penalty": 3.0,
            "balance_low": 8,
            "balance_high": 24,
            "balance_bonus": 1.5,
            "collapse_threshold": 4,
            "collapse_penalty": 15.0,
            "overheat_threshold": 26,
            "overheat_penalty": 3.0,
            "survival_exp_start": 15,
            "death_penalty_base": 100,
            "death_penalty_per_year": 10,
            "victory_bonus": 5000.0,
        }

    elif best_years <= 12:
        diagnosis = "EDUCATION STALL — Agent surviving short-term but not reaching the Education Unlock. Massively increase education incentive."
        params = {
            "base_reward": 1.0,
            "edu_goal": 21,
            "edu_pre_bonus_divisor": 5.0,
            "edu_unlock_bonus": 300.0,
            "enlightenment_bonus": 20.0,
            "pop_growth_threshold": 15,
            "pop_growth_penalty": 15.0,
            "tolerance_divisor": 8.0,
            "population_threshold": 35,
            "population_penalty": 5.0,
            "balance_low": 10,
            "balance_high": 22,
            "balance_bonus": 2.0,
            "collapse_threshold": 5,
            "collapse_penalty": 20.0,
            "overheat_threshold": 25,
            "overheat_penalty": 4.0,
            "survival_exp_start": 15,
            "death_penalty_base": 150,
            "death_penalty_per_year": 15,
            "victory_bonus": 5000.0,
        }

    elif best_years <= 20:
        diagnosis = "LATE COLLAPSE — Agent unlocking Education but failing to maintain systemic balance. Strengthen Stability Corridor."
        params = {
            "base_reward": 1.0,
            "edu_goal": 21,
            "edu_pre_bonus_divisor": 5.0,
            "edu_unlock_bonus": 100.0,
            "enlightenment_bonus": 10.0,
            "pop_growth_threshold": 12,
            "pop_growth_penalty": 25.0,
            "tolerance_divisor": 5.0,
            "population_threshold": 32,
            "population_penalty": 8.0,
            "balance_low": 11,
            "balance_high": 20,
            "balance_bonus": 3.0,
            "collapse_threshold": 5,
            "collapse_penalty": 30.0,
            "overheat_threshold": 24,
            "overheat_penalty": 6.0,
            "survival_exp_start": 12,
            "death_penalty_base": 200,
            "death_penalty_per_year": 20,
            "victory_bonus": 8000.0,
        }

    else:
        diagnosis = "ENDGAME STRUGGLE — Agent reaching late game but collapsing. Boost exponential survival rewards."
        params = {
            "base_reward": 1.0,
            "edu_goal": 21,
            "edu_pre_bonus_divisor": 5.0,
            "edu_unlock_bonus": 50.0,
            "enlightenment_bonus": 5.0,
            "pop_growth_threshold": 10,
            "pop_growth_penalty": 40.0,
            "tolerance_divisor": 3.0,
            "population_threshold": 30,
            "population_penalty": 10.0,
            "balance_low": 12,
            "balance_high": 19,
            "balance_bonus": 5.0,
            "collapse_threshold": 6,
            "collapse_penalty": 50.0,
            "overheat_threshold": 23,
            "overheat_penalty": 10.0,
            "survival_exp_start": 10,
            "death_penalty_base": 300,
            "death_penalty_per_year": 30,
            "victory_bonus": 10000.0,
        }

    log(f"ANALYST: Diagnosis: {diagnosis}", "ANALYST")
    log(f"ANALYST: Prescription: {json.dumps(params, indent=2)}", "ANALYST")
    return diagnosis, params

# ──────────────────────────────────────────────────────────────────────────────
# AGENT 4: WRITER — rewrites the reward function with new params
# ──────────────────────────────────────────────────────────────────────────────
def rewrite_reward(params, cycle, diagnosis):
    """Regenerates the reward shaping block in swarm_optimization_v1.py."""
    log(f"WRITER: Rewriting reward function with Cycle {cycle} parameters...", "WRITER")

    new_reward_block = f"""        # --- SWARM REWARD SHAPING vCYCLE{cycle}: {diagnosis[:60]} ---
        # AUTO-GENERATED by CYBERNETIC_MASTER.py — Cycle {cycle}
        current_year = int(self.unwrapped.V[8])
        pop_growth   = int(self.unwrapped.V[4])
        population   = int(self.unwrapped.V[6])
        education    = int(self.unwrapped.V[2])
        prod         = int(self.unwrapped.V[1])
        env_val      = int(self.unwrapped.V[5])
        sanitation   = int(self.unwrapped.V[0])
        qol          = int(self.unwrapped.V[3])

        custom_reward = {params['base_reward']}  # Survival pulse

        # 1. EDUCATION UNLOCK (Primary Objective)
        if education < {params['edu_goal']}:
            custom_reward += (education / {params['edu_pre_bonus_divisor']})
        else:
            custom_reward += {params['edu_unlock_bonus']}  # Breakthrough bonus
            if action[5] < 0.4:
                custom_reward += {params['enlightenment_bonus']}  # Reward Enlightenment

        # 2. DYNAMIC POPULATION DANGER (Curriculum of Tolerance)
        tolerance_factor = max(1.0, {params['tolerance_divisor']} - current_year)
        if pop_growth >= {params['pop_growth_threshold']}:
            custom_reward -= (pop_growth - {params['pop_growth_threshold']}) * ({params['pop_growth_penalty']} / tolerance_factor)
        if population >= {params['population_threshold']}:
            custom_reward -= (population - {params['population_threshold']}) * {params['population_penalty']}

        # 3. STABILITY CORRIDOR (Vester Balance Principle)
        for val in [env_val, sanitation, prod, qol]:
            if {params['balance_low']} <= val <= {params['balance_high']}:
                custom_reward += {params['balance_bonus']}   # Balance Bonus
            elif val < {params['collapse_threshold']}:
                custom_reward -= ({params['collapse_threshold']} - val) * {params['collapse_penalty']}  # Collapse Penalty
            elif val > {params['overheat_threshold']}:
                custom_reward -= (val - {params['overheat_threshold']}) * {params['overheat_penalty']}  # Overheat Penalty

        # 4. SURVIVAL PROGRESSION (Exponential)
        if current_year >= {params['survival_exp_start']}:
            custom_reward += 2 ** (current_year - {params['survival_exp_start']})

        # 5. TERMINAL REWARDS
        if done:
            if current_year >= 30:
                custom_reward += {params['victory_bonus']}  # VICTORY
            else:
                custom_reward -= ({params['death_penalty_base']} + current_year * {params['death_penalty_per_year']})

        return obs, custom_reward, done, truncated, info
"""

    with open(WRAPPER_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    # Replace the entire reward block between the marker and the final return
    new_content = re.sub(
        r"        # --- SWARM REWARD SHAPING.*?return obs, custom_reward, done, truncated, info\n",
        new_reward_block,
        content,
        flags=re.DOTALL
    )

    with open(WRAPPER_PATH, "w", encoding="utf-8") as f:
        f.write(new_content)

    log(f"WRITER: Reward function successfully rewritten. Cycle {cycle} params applied.", "WRITER")

# ──────────────────────────────────────────────────────────────────────────────
# AGENT 5: RESTARTER — kills old process, starts new one
# ──────────────────────────────────────────────────────────────────────────────
def kill_trainer(process):
    if process and process.poll() is None:
        log(f"RESTARTER: Terminating trainer PID {process.pid}...", "RESTARTER")
        process.terminate()
        time.sleep(3)
        if process.poll() is None:
            process.kill()
        log("RESTARTER: Trainer killed.", "RESTARTER")

def start_trainer():
    p = subprocess.Popen(
        [sys.executable, TRAINING_SCRIPT],
        cwd=SCRIPTS_DIR
    )
    log(f"RESTARTER: New trainer started (PID: {p.pid})", "RESTARTER")
    return p

def save_state(cycle, best, diagnosis):
    state = {"cycle": cycle, "best_years": best, "diagnosis": diagnosis, "timestamp": str(datetime.now())}
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    return {"cycle": 0, "best_years": 0}

# ──────────────────────────────────────────────────────────────────────────────
# MASTER LOOP
# ──────────────────────────────────────────────────────────────────────────────
def master_loop():
    os.makedirs(RESULTS_DIR, exist_ok=True)

    log("=" * 70, "MASTER")
    log("CYBERNETIC MASTER — AUTONOMOUS SELF-CORRECTING TRAINING LOOP", "MASTER")
    log(f"  Target: {TARGET_YEARS} years survival", "MASTER")
    log(f"  Stall Detection: {STALL_THRESHOLD // 60} minutes", "MASTER")
    log(f"  Scripts Dir: {SCRIPTS_DIR}", "MASTER")
    log("=" * 70, "MASTER")
    log("Agents active: OBSERVER | ANALYST | WRITER | TRAINER | RESTARTER", "MASTER")
    log("=" * 70, "MASTER")

    # Load previous state if resuming
    state = load_state()
    cycle = state.get("cycle", 0)

    # On startup: immediately apply a fresh reward based on current best
    baseline_count, baseline_best = observe()
    diagnosis, params = analyse(baseline_best, cycle)
    rewrite_reward(params, cycle, diagnosis)

    process = start_trainer()
    last_count = baseline_count
    last_improvement_time = time.time()
    cycle_best = baseline_best

    while True:
        time.sleep(CHECK_INTERVAL)

        # ── OBSERVER ──────────────────────────────────────────────────────────
        current_count, current_best = observe()
        new_records = current_count - last_count

        log(f"OBSERVER: Best={current_best}yr | NewRecords={new_records} | Cycle={cycle}", "OBSERVER")

        # ── VICTORY CHECK ─────────────────────────────────────────────────────
        if current_best >= TARGET_YEARS:
            log("=" * 70, "MASTER")
            log(f"VICTORY! {current_best} YEARS SURVIVED! TARGET ACHIEVED!", "MASTER")
            log("=" * 70, "MASTER")
            kill_trainer(process)
            save_state(cycle, current_best, "VICTORY")
            break

        # ── TRAINER CRASH? ────────────────────────────────────────────────────
        if process.poll() is not None:
            log(f"OBSERVER: Trainer process died (exit code {process.poll()}). Restarting...", "OBSERVER")
            cycle += 1
            diagnosis, params = analyse(current_best, cycle)
            rewrite_reward(params, cycle, diagnosis)
            save_state(cycle, current_best, diagnosis)
            process = start_trainer()
            last_count = current_count
            last_improvement_time = time.time()
            cycle_best = current_best
            continue

        # ── IMPROVEMENT TRACKING ──────────────────────────────────────────────
        if current_best > cycle_best:
            log(f"OBSERVER: New record! {cycle_best} → {current_best} years! Resetting stall timer.", "OBSERVER")
            cycle_best = current_best
            last_improvement_time = time.time()

        if new_records > 0:
            last_improvement_time = time.time()

        last_count = current_count

        # ── STALL DETECTION → ANALYST + WRITER + RESTARTER ───────────────────
        stall_time = time.time() - last_improvement_time
        log(f"OBSERVER: Stall timer: {stall_time / 60:.1f} / {STALL_THRESHOLD // 60} min", "OBSERVER")

        if stall_time >= STALL_THRESHOLD:
            log(f"STALL DETECTED ({stall_time / 60:.0f} min without new record). Activating ANALYST...", "MASTER")

            cycle += 1
            diagnosis, params = analyse(current_best, cycle)

            log("Activating WRITER...", "MASTER")
            rewrite_reward(params, cycle, diagnosis)

            log("Activating RESTARTER...", "MASTER")
            kill_trainer(process)
            save_state(cycle, current_best, diagnosis)
            process = start_trainer()

            last_count, _ = observe()
            last_improvement_time = time.time()
            cycle_best = current_best

            log(f"FEEDBACK LOOP COMPLETE. Cycle {cycle} running with new parameters.", "MASTER")

if __name__ == "__main__":
    master_loop()

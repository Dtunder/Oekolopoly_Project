"""
CURRICULUM_TRAINER.PY - 3-Stage Curriculum Learning for Oekolopoly
====================================================================

Stage 1: Survive 10 years  --> saves stage1_model.zip
Stage 2: Survive 20 years  --> saves stage2_model.zip (starts from Stage 1)
Stage 3: Survive 30 years  --> saves stage3_model.zip (starts from Stage 2)

Each stage has its OWN focused reward function.
The key insight: reward only what matters for THIS stage, not everything at once.
"""

import gymnasium as gym
import numpy as np
import sys
import os
import torch.nn as nn
from sb3_contrib import RecurrentPPO
from stable_baselines3.common.vec_env import DummyVecEnv
from stable_baselines3.common.callbacks import BaseCallback, CheckpointCallback, EvalCallback

# === PATH SETUP ===
SCRIPTS_DIR = r"G:\Meine Ablage\Oekolopoly_Project\scripts"
RESULTS_DIR = r"G:\Meine Ablage\Oekolopoly_Project\results"
CHECKPOINT_DIR = os.path.join(RESULTS_DIR, "curriculum_checkpoints")
LOG_PATH = os.path.join(RESULTS_DIR, "curriculum_log.txt")

sys.path.insert(0, SCRIPTS_DIR)
sys.path.insert(0, r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2")

os.makedirs(CHECKPOINT_DIR, exist_ok=True)

# === MOCK PYGAME ===
from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

import oekolopoly.oekolopoly

# === LSTM PATCH ===
orig_lstm_init = nn.LSTM.__init__
def patched_lstm_init(self, input_size, *args, **kwargs):
    orig_lstm_init(self, int(input_size), *args, **kwargs)
nn.LSTM.__init__ = patched_lstm_init


# ===========================================================================
# STAGE-SPECIFIC REWARD WRAPPERS & UTILITIES
# ===========================================================================

class PointNormalizer(gym.Wrapper):
    """
    Ensures every action is valid by scaling points to fit the available budget.
    This prevents the 'Step 1 death' where random actions exceed starting points.
    """
    def step(self, action):
        # The original environment expects actions to be in a specific range.
        # We intercept the action, normalize it, and pass it on.
        v = self.unwrapped.V
        available_points = int(v[9])
        
        # Shift action to be 0-based for calculation (OekoEnv shifts it back)
        # Action space: [29, 57, 29, 29, 29, 11]
        # Amin: [0, -28, 0, 0, 0, -5]
        
        # POINT NORMALIZATION: Scale down if we exceed budget
        # We must use floor to ensure we NEVER exceed the budget after rounding
        point_actions = action[:5].astype(float)
        
        # 1. GREED LIMITER: Clip actions to prevent pushing boxes > 29 or < 1
        # Boxes: 0:Sanitation, 1:Prod (special), 2:Edu, 3:QoL, 4:PopGrowth
        for i in [0, 2, 3, 4]:
            current_val = v[i]
            # max change we can allow
            max_add = 29 - current_val
            min_sub = current_val - 1
            # Note: action[i] is raw 0-28. Amin is 0. So action[i] is already 'add'
            action[i] = min(action[i], max_add)
            
        # Production (Box 1) special handling (-28 to 28)
        current_prod = v[1]
        max_add_prod = 29 - current_prod
        max_sub_prod = current_prod - 1
        # action[1] is raw 0-56. Amin is -28.
        # We clip the 'change' to stay within [1, 29]
        # raw_change = action[1] - 28
        action[1] = min(max(action[1], 28 - max_sub_prod), 28 + max_add_prod)

        # 2. SCALING: Stay under budget
        point_actions = action[:5].astype(float)
        requested_relative = point_actions - [0, 28, 0, 0, 0]
        total_requested = np.sum(np.abs(requested_relative))
        
        if total_requested > available_points and total_requested > 0:
            scale = available_points / total_requested
            scaled_relative = requested_relative * scale
            final_relative = np.floor(np.abs(scaled_relative)) * np.sign(scaled_relative)
            
            while np.sum(np.abs(final_relative)) > available_points:
                idx = np.argmax(np.abs(final_relative))
                final_relative[idx] -= np.sign(final_relative[idx])
            
            action[:5] = (final_relative + [0, 28, 0, 0, 0]).astype(int)


        return self.env.step(action)



class Stage1Wrapper(gym.Wrapper):

    """
    Stage 1: Survive 10 years.
    Focus: Basic survival. Punish death early. Reward just staying alive.
    Simple and stable — builds the foundation.
    """
    def step(self, action):
        obs, reward, done, truncated, info = self.env.step(action)
        v = self.unwrapped.V
        year        = int(v[8])
        education   = int(v[2])
        pop_growth  = int(v[4])
        population  = int(v[6])
        env_val     = int(v[5])
        sanitation  = int(v[0])

        # Normalized rewards for stability (Targeting -5 to +5 range)
        r = 0.1  # Clear positive reward for each step alive
        
        # Education progress
        r += education / 20.0

        # Avoid population explosion
        if pop_growth >= 18:
            r -= 0.5

        # Avoid Utopia crash
        if env_val < 3 or sanitation < 3:
            r -= 1.0

        if done:
            if year >= 10:
                r += 10.0   # Clear Goal reward
            else:
                # Penalty for failing
                r -= 5.0



        return obs, r, done, truncated, info


class Stage2Wrapper(gym.Wrapper):
    """
    Stage 2: Survive 20 years.
    STRATEGY: Quintet Formula (Systemic Balance).
    """
    def step(self, action):
        obs, reward, done, truncated, info = self.env.step(action)
        v = self.unwrapped.V
        year, education, qol, env_val, sanitation, politics = int(v[8]), int(v[2]), int(v[3]), int(v[5]), int(v[0]), int(v[7])

        # AXIOM WEIGHTS (0.0 to 1.0)
        ax_edu = min(education / 21.0, 1.0)
        ax_pol = 1.0 if politics >= 0 else 0.0
        ax_qol = min(qol / 15.0, 1.0)
        ax_env = min(env_val / 10.0, 1.0)
        ax_san = min(sanitation / 10.0, 1.0)
        
        # Quintet Score
        score = ax_edu + ax_pol + ax_qol + ax_env + ax_san
        
        # Base Reward: Education + Survival
        r = (education / 5.0) + 0.1
        
        # QUINTET BONUS: Multiplier for keeping all 5 axiomes alive
        if score >= 4.5:   r *= 2.0   # Golden State
        elif score >= 3.5: r *= 1.2   # Silver State
        
        # Soft Safety Margins
        for val in [education, qol, env_val, sanitation]:
            if val >= 28 or val <= 2: r -= 1.0
        
        if qol < 5: r -= 3.0
            
        if done:
            if year >= 20: r += 500.0
            elif education >= 21: r += 100.0
            else: r -= 5.0

        return obs, r, done, truncated, info






class Stage3Wrapper(gym.Wrapper):
    """
    Stage 3: Survive 30 years.
    STRATEGY: Systemic Zen (Endgame Balance).
    """
    def step(self, action):
        obs, reward, done, truncated, info = self.env.step(action)
        v = self.unwrapped.V
        year, qol, env_val, sanitation = int(v[8]), int(v[3]), int(v[5]), int(v[0])

        # Endgame Zen: Centering all values around 15
        boxes = [int(v[i]) for i in range(7)]
        r = 0.1
        for val in boxes:
            dist = abs(val - 15)
            if dist > 8: r -= (dist - 8) * 0.1
        
        # High reward for high QoL in the endgame
        r += qol / 5.0
        
        # Exponential survival bonus for year 20-30
        if year >= 20:
            r += 2.0 ** (year - 20)

        if done:
            if year >= 30: r += 2000.0
            else: r -= 10.0

        return obs, r, done, truncated, info




# ===========================================================================
# CALLBACK & UTILITIES
# ===========================================================================

class EntropyDecayCallback(BaseCallback):
    """
    Gradually reduces entropy coefficient to shift from exploration to exploitation.
    """
    def __init__(self, start_ent, end_ent, total_steps, verbose=0):
        super().__init__(verbose)
        self.start_ent = start_ent
        self.end_ent = end_ent
        self.total_steps = total_steps

    def _on_step(self) -> bool:
        progress = min(self.num_timesteps / self.total_steps, 1.0)
        new_ent = self.start_ent + progress * (self.end_ent - self.start_ent)
        self.model.ent_coef = new_ent
        return True

class StageLogger(BaseCallback):
    def __init__(self, stage_target, log_path):
        super().__init__()
        self.stage_target = stage_target
        self.log_path = log_path
        self.best = 0
        self.target_hit = False

    def _on_step(self):
        for info in self.locals.get("infos", []):
            if "episode" in info:
                ep_len = int(info["episode"]["l"])
                if ep_len > self.best:
                    self.best = ep_len
                    # Get final state for analysis
                    v = self.training_env.get_attr("V")[0]
                    state_str = f"S:{int(v[0])} P:{int(v[1])} E:{int(v[2])} Q:{int(v[3])} Pg:{int(v[4])} Env:{int(v[5])} Pop:{int(v[6])} Pol:{int(v[7])}"
                    
                    msg = f"[Stage {self.stage_target}yr] NEW RECORD: {ep_len} years at step {self.num_timesteps} | {state_str}"
                    print(msg, flush=True)
                    with open(self.log_path, "a") as f:
                        f.write(msg + "\n")
                
                if ep_len >= self.stage_target and not self.target_hit:
                    self.target_hit = True
                    msg = f"[Stage {self.stage_target}yr] *** TARGET REACHED: {ep_len} years! ***"
                    print(msg, flush=True)
                    with open(self.log_path, "a") as f:
                        f.write(msg + "\n")
                    return False
        return True



from stable_baselines3.common.monitor import Monitor

def make_env(WrapperClass):
    def _init():
        base_env = gym.make("Oekolopoly-v2")
        # 1. Ensure actions are always valid
        env = PointNormalizer(base_env)
        # 2. Wrap with Monitor for logs
        env = Monitor(env)
        # 3. Add stage-specific rewards
        return WrapperClass(env)
    return _init



def run_stage(stage_num, wrapper_class, target_years, max_steps, model_path_in, model_path_out):
    print(f"\n{'='*60}")
    print(f"  STAGE {stage_num}: Training to survive {target_years} YEARS")
    print(f"{'='*60}")
    
    # 1. Check if we should resume from a checkpoint
    import glob
    checkpoints = glob.glob(os.path.join(CHECKPOINT_DIR, f"stage{stage_num}_checkpoint_*_steps.zip"))
    latest_checkpoint = None
    if checkpoints:
        latest_checkpoint = max(checkpoints, key=os.path.getctime).replace(".zip", "")
        print(f"  [RESUME] Found checkpoint for Stage {stage_num}: {latest_checkpoint}")

    with open(LOG_PATH, "a") as f:
        f.write(f"\n=== STAGE {stage_num} {'RESUME' if latest_checkpoint else 'START'}: target={target_years}yr ===\n")

    eval_env = DummyVecEnv([make_env(wrapper_class)])
    train_env = DummyVecEnv([make_env(wrapper_class)])

    # Determine starting model
    actual_path_in = latest_checkpoint if latest_checkpoint else model_path_in

    if actual_path_in and os.path.exists(actual_path_in + ".zip"):
        print(f"  Loading model from: {actual_path_in}")
        model = RecurrentPPO.load(actual_path_in, env=train_env)
        model.set_env(train_env)
        model.learning_rate = 3e-4
    else:
        print(f"  Training from scratch (Stage {stage_num}).")
        model = RecurrentPPO(
            "MlpLstmPolicy",
            train_env,
            verbose=1,
            learning_rate=3e-4,
            n_steps=512,
            batch_size=64,
            n_epochs=10,
            ent_coef=0.08, # Higher exploration start
            clip_range=0.2,
            policy_kwargs=dict(lstm_hidden_size=128, n_lstm_layers=2),
        )


    # CALLBACKS
    checkpoint_cb = CheckpointCallback(
        save_freq=50000,
        save_path=CHECKPOINT_DIR,
        name_prefix=f"stage{stage_num}_checkpoint"
    )

    eval_cb = EvalCallback(
        eval_env,
        best_model_save_path=os.path.join(CHECKPOINT_DIR, f"stage{stage_num}_best"),
        log_path=CHECKPOINT_DIR,
        eval_freq=10000,
        deterministic=True,
        render=False
    )
    
    entropy_cb = EntropyDecayCallback(
        start_ent=0.08,
        end_ent=0.01,
        total_steps=max_steps
    )

    stage_cb = StageLogger(stage_target=target_years, log_path=LOG_PATH)

    model.learn(
        total_timesteps=max_steps,
        callback=[stage_cb, checkpoint_cb, eval_cb, entropy_cb],
        reset_num_timesteps=False if actual_path_in else True
    )



    model.save(model_path_out)
    best = stage_cb.best
    print(f"\n  Stage {stage_num} complete. Best: {best} years. Model saved to: {model_path_out}")
    with open(LOG_PATH, "a") as f:
        f.write(f"=== STAGE {stage_num} END: best={best}yr ===\n")

    return stage_cb.target_hit, best



# ===========================================================================
# MAIN CURRICULUM
# ===========================================================================

if __name__ == "__main__":
    with open(LOG_PATH, "a") as f:
        f.write("\n\n====== CURRICULUM TRAINING RESUMED ======\n")

    stage1_out = os.path.join(CHECKPOINT_DIR, "stage1_model")
    stage2_out = os.path.join(CHECKPOINT_DIR, "stage2_model")
    stage3_out = os.path.join(CHECKPOINT_DIR, "stage3_model")

    # --- Stage 1: Survive 10 Years ---
    if os.path.exists(stage1_out + ".zip"):
        print("\n[SKIP] Stage 1 already complete. Loading model.")
        hit1, best1 = True, 10
    else:
        hit1, best1 = run_stage(
            stage_num=1,
            wrapper_class=Stage1Wrapper,
            target_years=10,
            max_steps=500_000,
            model_path_in=None,
            model_path_out=stage1_out
        )

    # --- Stage 2: Survive 20 Years ---
    if os.path.exists(stage2_out + ".zip"):
        print("\n[SKIP] Stage 2 already complete. Loading model.")
        hit2, best2 = True, 20
    else:
        # We can also check if there's a checkpoint to resume from within stage 2!
        # For now, we start Stage 2 from Stage 1's final result.
        hit2, best2 = run_stage(
            stage_num=2,
            wrapper_class=Stage2Wrapper,
            target_years=20,
            max_steps=1_000_000,
            model_path_in=stage1_out,
            model_path_out=stage2_out
        )


    # --- Stage 3: Survive 30 Years ---
    hit3, best3 = run_stage(
        stage_num=3,
        wrapper_class=Stage3Wrapper,
        target_years=30,
        max_steps=800_000,
        model_path_in=stage2_out,
        model_path_out=stage3_out
    )

    print("\n" + "="*60)
    print(f"  CURRICULUM COMPLETE")
    print(f"  Stage 1 (10yr): {'REACHED' if hit1 else f'Best={best1}'}")
    print(f"  Stage 2 (20yr): {'REACHED' if hit2 else f'Best={best2}'}")
    print(f"  Stage 3 (30yr): {'REACHED' if hit3 else f'Best={best3}'}")
    print("="*60)

    if hit3:
        print("\n*** 30-YEAR WORLD RECORD ACHIEVED! ***")
    
    with open(LOG_PATH, "a") as f:
        f.write("====== CURRICULUM TRAINING END ======\n")


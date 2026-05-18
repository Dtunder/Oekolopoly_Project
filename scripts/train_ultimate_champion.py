import gymnasium as gym
import numpy as np
import sys
import os
import torch
import torch.nn as nn
from sb3_contrib import RecurrentPPO
from stable_baselines3.common.callbacks import CheckpointCallback, BaseCallback

# GLOBAL PATCH: Force torch to accept int64 as int for LSTM (Windows Fix)
orig_lstm_init = nn.LSTM.__init__
def patched_lstm_init(self, input_size, *args, **kwargs):
    orig_lstm_init(self, int(input_size), *args, **kwargs)
nn.LSTM.__init__ = patched_lstm_init

# Mock pygame
from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

# Use relative paths for "World Class" portability
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
repo_path = os.path.join(PROJECT_ROOT, "oekolopoly_v2")
sys.path.append(repo_path)
import oekolopoly.oekolopoly
from swarm_optimization_v1 import OekolopolySwarmWrapper

CHECKPOINT_DIR = os.path.join(PROJECT_ROOT, "results", "checkpoints")
os.makedirs(CHECKPOINT_DIR, exist_ok=True)

class MilestoneLogger(BaseCallback):
    """Logs every time a new survival record is broken."""
    def __init__(self, log_path, verbose=0):
        super().__init__(verbose)
        self.log_path = log_path
        self.best_survival = 0

    def _on_step(self) -> bool:
        infos = self.locals.get("infos", [])
        for info in infos:
            ep_len = info.get("episode", {}).get("l", 0)
            if ep_len > self.best_survival:
                self.best_survival = ep_len
                with open(self.log_path, "a") as f:
                    f.write(f"NEW RECORD at step {self.num_timesteps}: {ep_len} years survived\n")
        return True

def train_ultimate_champion():
    print("--- SWARM ULTIMATE MISSION v2: Training World Record Champion (2M Steps) ---")
    print("--- CHECKPOINTING ACTIVE: Saving every 500,000 steps ---")

    base_env = gym.make("Oekolopoly-v2")
    env = OekolopolySwarmWrapper(base_env)

    # --- TURBO OPTIMIZATION v6 ---
    model = RecurrentPPO(
        "MlpLstmPolicy",
        env,
        verbose=1,
        learning_rate=0.0005,       # Increased for faster breakout
        n_steps=512,
        batch_size=64,
        n_epochs=12,                # More epochs
        ent_coef=0.08,              # Much higher exploration
        clip_range=0.3,
        policy_kwargs=dict(
            lstm_hidden_size=128,
            n_lstm_layers=2
        ),
        tensorboard_log="./ppo_ultimate_tensorboard/"
    )



    # 1. Auto-save every 50k steps (more frequent for the regulator to see)
    checkpoint_cb = CheckpointCallback(
        save_freq=50000,
        save_path=CHECKPOINT_DIR,
        name_prefix="ultimate_checkpoint"
    )


    # 2. Log every new survival record
    milestone_log = os.path.join(PROJECT_ROOT, "results", "survival_records.txt")
    milestone_cb = MilestoneLogger(log_path=milestone_log)

    print("Initiating the 1,500,000 step journey to absolute systemic mastery...")
    model.learn(
        total_timesteps=1500000,
        callback=[checkpoint_cb, milestone_cb]
    )


    save_path = os.path.join(repo_path, "trained_agents", "oekolopoly_ULTIMATE_champion_2m")
    model.save(save_path)
    print(f"THE ULTIMATE WORLD RECORD MODEL HAS BEEN SAVED TO {save_path}")

if __name__ == "__main__":
    train_ultimate_champion()

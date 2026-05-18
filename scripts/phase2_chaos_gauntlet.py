import gymnasium as gym
import numpy as np
import sys
import os
import torch
import torch.nn as nn
from sb3_contrib import RecurrentPPO
from stable_baselines3.common.callbacks import CheckpointCallback

# GLOBAL PATCH: Windows int64 fix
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

class ChaosWrapper(gym.Wrapper):
    """
    BUG FIX: The obs returned after injecting chaos was stale.
    We now re-read the observation from the env after mutation.
    """
    def reset(self, **kwargs):
        obs, info = super().reset(**kwargs)
        chaos_roll = np.random.random()
        if chaos_roll < 0.20:
            self.unwrapped.V[6] = np.random.randint(22, 28)  # Pop high
            self.unwrapped.V[5] = np.random.randint(2, 6)    # Env low
            # Re-build observation to reflect the mutated state
            # Observation = V - Vmin (from oeko_env.py line 554)
            obs = self.unwrapped.V - self.unwrapped.Vmin
            print("--- CHAOS: ADVERSARIAL RESET ACTIVE ---")
        return obs, info

def run_phase_2():
    print("--- PHASE 2: STARTING CHAOS GAUNTLET ---")
    base_env = gym.make("Oekolopoly-v2")
    env = ChaosWrapper(OekolopolySwarmWrapper(base_env))

    model_path = os.path.join(repo_path, "trained_agents", "oekolopoly_ULTIMATE_champion_2m")
    if not os.path.exists(model_path + ".zip"):
        print("FATAL: Phase 1 model not found! Run train_ultimate_champion.py first.")
        return

    model = RecurrentPPO.load(model_path, env=env)
    print("Phase 1 model loaded. Injecting chaos training for 500,000 steps...")

    checkpoint_cb = CheckpointCallback(
        save_freq=250000,
        save_path=os.path.join(PROJECT_ROOT, "results", "checkpoints"),
        name_prefix="chaos_checkpoint"
    )

    model.learn(total_timesteps=500000, callback=checkpoint_cb)

    save_path = os.path.join(repo_path, "trained_agents", "oekolopoly_chaos_hardened")
    model.save(save_path)
    print(f"Phase 2 Complete. Hardened model saved to {save_path}")

if __name__ == "__main__":
    run_phase_2()

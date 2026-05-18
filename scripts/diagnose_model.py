import gymnasium as gym
import numpy as np
import sys
import os
import torch
import torch.nn as nn
from sb3_contrib import RecurrentPPO

# GLOBAL PATCH
orig_lstm_init = nn.LSTM.__init__
def patched_lstm_init(self, input_size, *args, **kwargs):
    orig_lstm_init(self, int(input_size), *args, **kwargs)
nn.LSTM.__init__ = patched_lstm_init

# Mock pygame
from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

repo_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2"
sys.path.append(repo_path)
import oekolopoly.oekolopoly
from curriculum_trainer import PointNormalizer
from stable_baselines3.common.monitor import Monitor


def run_diagnostic():
    print("--- MODEL DIAGNOSTIC: FINDING THE KILLER ---")
    model_path = r"G:\Meine Ablage\Oekolopoly_Project\results\curriculum_checkpoints\stage2_checkpoint_780302_steps.zip"





    
    base_env = gym.make("Oekolopoly-v2")
    env = PointNormalizer(base_env)
    env = Monitor(env)
    
    model = RecurrentPPO.load(model_path, env=env)

    
    V_NAMES = ["Sanitation", "Production", "Education", "QoL", 
               "PopGrowth", "Environment", "Population", "Politics", 
               "Round", "Points"]

    for i in range(10):
        obs, _ = env.reset()
        done = False
        lstm_state = None
        episode_start = np.array([True])
        
        while not done:
            action, lstm_state = model.predict(obs, state=lstm_state, episode_start=episode_start, deterministic=True)
            obs, reward, done, _, info = env.step(action)
            episode_start = np.array([False])
        
        # Get final state from unwrapped env
        final_v = env.unwrapped.V
        year = final_v[8]
        reason = info.get('done_reason', 'Unknown')
        detail = info.get('done_reason_detail', 'N/A')
        
        print(f"Game {i+1}: Survived {year} years. Reason: {reason} ({detail})")
        print(f"   Final State: {dict(zip(V_NAMES, final_v))}\n")

if __name__ == "__main__":
    run_diagnostic()

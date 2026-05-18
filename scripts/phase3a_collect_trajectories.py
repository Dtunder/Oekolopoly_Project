import gymnasium as gym
import numpy as np
import sys
import os
import torch
import torch.nn as nn
from sb3_contrib import RecurrentPPO
import pickle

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

def collect_trajectories(num_games=5000):
    print(f"--- PHASE 3A: DATA COLLECTION ({num_games} GAMES) ---")
    
    # Load Phase 2 hardened model
    model_path = os.path.join(repo_path, "trained_agents", "oekolopoly_chaos_hardened")
    if not os.path.exists(model_path + ".zip"):
        print("Falling back to Phase 1 model for data collection...")
        model_path = os.path.join(repo_path, "trained_agents", "oekolopoly_ULTIMATE_champion_2m")

    base_env = gym.make("Oekolopoly-v2")
    env = OekolopolySwarmWrapper(base_env)
    
    model = RecurrentPPO.load(model_path, env=env)
    print("Model loaded. Generating expert trajectories...")

    trajectories = []
    
    for game_idx in range(num_games):
        obs, _ = env.reset()
        lstm_state = None
        done = False
        episode_start = np.array([True])  # True only for the very first step
        
        observations = []
        actions = []
        rewards = []
        
        while not done:
            observations.append(obs.copy())
            
            action, lstm_state = model.predict(
                obs, state=lstm_state,
                episode_start=episode_start,
                deterministic=False  # Slight exploration for dataset diversity
            )
            
            actions.append(action)
            
            obs, reward, done, _, _ = env.step(action)
            rewards.append(reward)
            # BUG FIX: must be False after first step so LSTM keeps its memory
            episode_start = np.array([False])
            
        # Calculate Returns-To-Go (RTG) backward
        rtgs = []
        discounted_sum = 0
        for r in reversed(rewards):
            discounted_sum = r + discounted_sum # gamma = 1.0
            rtgs.insert(0, discounted_sum)
            
        traj = {
            "observations": np.array(observations),
            "actions": np.array(actions),
            "rewards": np.array(rewards),
            "returns_to_go": np.array(rtgs)
        }
        trajectories.append(traj)
        
        if (game_idx + 1) % 500 == 0:
            print(f"Collected {game_idx + 1} / {num_games} games...")

    # Save dataset
    save_dir = os.path.join(PROJECT_ROOT, "results")
    os.makedirs(save_dir, exist_ok=True)
    dataset_path = os.path.join(save_dir, "expert_trajectories.pkl")
    
    with open(dataset_path, "wb") as f:
        pickle.dump(trajectories, f)
        
    print(f"Phase 3A Complete. Dataset saved to {dataset_path} containing {len(trajectories)} trajectories.")

if __name__ == "__main__":
    collect_trajectories()

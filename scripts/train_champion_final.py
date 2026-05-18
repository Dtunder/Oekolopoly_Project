import gymnasium as gym
import numpy as np
import sys
import os
from stable_baselines3 import PPO

# Mock pygame
from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

repo_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2"
sys.path.append(repo_path)
import oekolopoly.oekolopoly
from swarm_optimization_v1 import OekolopolySwarmWrapper

def train_champion():
    print("--- Swarm Phase 2: Training Champion Agent (1,000,000 steps) ---")
    base_env = gym.make("Oekolopoly-v2")
    
    # We use the Trial 6 parameters for the wrapper and the model
    # (Note: In a production environment, we'd pass these weights to the wrapper __init__)
    env = OekolopolySwarmWrapper(base_env)
    
    # Trial 6 Hyperparameters
    model = PPO(
        "MlpPolicy", 
        env, 
        verbose=1,
        learning_rate=0.000362,
        n_steps=2048,
        batch_size=64,
        ent_coef=0.0131,
        policy_kwargs=dict(net_arch=[128, 128]),
        tensorboard_log="./ppo_champion_tensorboard/"
    )
    
    print("Beginning the 1,000,000 step journey to full stabilization...")
    model.learn(total_timesteps=1000000)
    
    save_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2\trained_agents\oekolopoly_champion_1m"
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    model.save(save_path)
    print(f"🏆 CHAMPION MODEL SAVED TO {save_path}")

if __name__ == "__main__":
    train_champion()

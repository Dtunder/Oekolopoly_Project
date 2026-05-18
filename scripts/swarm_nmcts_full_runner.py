import gymnasium as gym
import numpy as np
import torch
import sys
import os
from stable_baselines3 import PPO

# Mock pygame
from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

repo_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2"
sys.path.append(repo_path)
import oekolopoly.oekolopoly

# Import our custom wrapper
from swarm_optimization_v1 import OekolopolySwarmWrapper

class NMCTS_Controller:
    def __init__(self, model_path, env_id="Oekolopoly-v2"):
        # We must use the SAME wrapper as the training
        base_env = gym.make(env_id)
        self.env = OekolopolySwarmWrapper(base_env)
        self.model = PPO.load(model_path, env=self.env)
        
    def run_episode(self):
        print("--- Swarm Task: Evaluating Optimized Agent v2 ---")
        obs, info = self.env.reset()
        done = False
        total_reward = 0
        
        while not done:
            action, _ = self.model.predict(obs, deterministic=True)
            obs, reward, done, truncated, info = self.env.step(action)
            total_reward += reward
            
            # Print state of the 8 variables
            v = self.env.unwrapped.V
            print(f"Year {v[8]:2.0f} | San:{v[0]:2.0f} Prd:{v[1]:2.0f} Edu:{v[2]:2.0f} QoL:{v[3]:2.0f} Env:{v[5]:2.0f} | Rew:{reward:5.2f}")
            
        print(f"\nEpisode Finished at Year {self.env.unwrapped.V[8]}")
        print(f"Total Cumulative Reward: {total_reward:.2f}")

if __name__ == "__main__":
    model_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2\trained_agents\swarm_optimized_v2"
    if os.path.exists(model_path + ".zip"):
        controller = NMCTS_Controller(model_path)
        controller.run_episode()
    else:
        print("Model not found. Training still in progress.")

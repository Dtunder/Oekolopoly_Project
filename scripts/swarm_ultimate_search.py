import gymnasium as gym
import numpy as np
import pandas as pd
import torch
import sys
import os
import time
from stable_baselines3 import PPO

# Mock pygame
from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

repo_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2"
sys.path.append(repo_path)
import oekolopoly.oekolopoly
from swarm_optimization_v1 import OekolopolySwarmWrapper

def run_infinite_search(model_path, duration_hours=7):
    print(f"--- SWARM 7-HOUR MISSION: CONTINUOUS SEARCH ACTIVE ---")
    base_env = gym.make("Oekolopoly-v2")
    env = OekolopolySwarmWrapper(base_env)
    model = PPO.load(model_path, env=env)
    
    start_time = time.time()
    results = []
    
    # Run for the specified duration
    while (time.time() - start_time) < (duration_hours * 3600):
        obs, info = env.reset()
        done = False
        game_reward = 0
        
        while not done:
            # We add a small amount of noise to the actions to explore different paths
            action, _ = model.predict(obs, deterministic=False) 
            obs, reward, done, truncated, info = env.step(action)
            game_reward += reward
            
        final_year = env.unwrapped.V[8]
        results.append({"year": final_year, "reward": game_reward})
        print(f"Game Finished: Year {final_year:2.0f} | Score: {game_reward:6.2f}")
        
        # Save progress every 5 games
        if len(results) % 5 == 0:
            df = pd.DataFrame(results)
            df.to_csv(r"G:\Meine Ablage\Oekolopoly_Project\results\seven_hour_mission_log.csv", index=False)

if __name__ == "__main__":
    champ_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2\trained_agents\oekolopoly_champion_1m"
    run_infinite_search(champ_path)

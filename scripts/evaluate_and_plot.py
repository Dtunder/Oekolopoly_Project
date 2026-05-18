import gymnasium as gym
import numpy as np
import matplotlib.pyplot as plt
import os
import sys
from stable_baselines3 import PPO

# Mock pygame
from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

repo_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2"
sys.path.append(repo_path)
import oekolopoly.oekolopoly
from swarm_optimization_v1 import OekolopolySwarmWrapper

def evaluate_and_plot(champion_path, baseline_path=None, num_episodes=50):
    print("--- Swarm Command Center: Beginning Final Evaluation ---")
    
    # 1. Setup Environments
    base_env = gym.make("Oekolopoly-v2")
    wrapped_env = OekolopolySwarmWrapper(base_env)
    
    # 2. Load Models
    champion = PPO.load(champion_path)
    print(f"Loaded Champion from {champion_path}")
    
    results = {"champion": [], "baseline": []}
    
    # 3. Evaluate Champion
    print(f"Evaluating Champion across {num_episodes} episodes...")
    for _ in range(num_episodes):
        obs, info = wrapped_env.reset()
        done = False
        while not done:
            action, _ = champion.predict(obs, deterministic=True)
            obs, reward, done, truncated, info = wrapped_env.step(action)
        results["champion"].append(wrapped_env.unwrapped.V[8]) # Store years survived
        
    # 4. Generate Visualization
    plt.figure(figsize=(10, 6))
    plt.hist(results["champion"], bins=range(1, 32), alpha=0.7, label='Optimized Champion', color='green')
    plt.axvline(np.mean(results["champion"]), color='darkgreen', linestyle='dashed', linewidth=2, label=f'Avg: {np.mean(results["champion"]):.1f} Years')
    
    plt.title("Oekolopoly Survival Performance: Optimized Agent", fontsize=14)
    plt.xlabel("Years Survived", fontsize=12)
    plt.ylabel("Frequency (Episodes)", fontsize=12)
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    
    plot_path = r"G:\Meine Ablage\Oekolopoly_Project\results\survival_comparison.png"
    os.makedirs(os.path.dirname(plot_path), exist_ok=True)
    plt.savefig(plot_path)
    print(f"🏆 EVALUATION COMPLETE. PLOT SAVED TO {plot_path}")

if __name__ == "__main__":
    champ_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2\trained_agents\oekolopoly_champion_1m"
    if os.path.exists(champ_path + ".zip"):
        evaluate_and_plot(champ_path)
    else:
        print("Waiting for training to complete...")

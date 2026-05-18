import sys
import numpy as np
import os

# Add repo to path
repo_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2"
sys.path.append(repo_path)

from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

import gymnasium as gym
import oekolopoly.oekolopoly

def sensitivity_analysis():
    print("--- Swarm Task: Sensitivity Analysis of Kybernetien ---")
    env = gym.make("Oekolopoly-v2")
    env.reset()
    
    variables = env.unwrapped.V_NAMES[:8]
    impact_matrix = np.zeros((8, 8))
    
    # We will perturb each variable by 1 unit and see the effect on all others in one step
    # This approximates the 'Impact Matrix' of Frederic Vester
    for i in range(8):
        for j in range(8):
            # Reset and perturb
            env.reset()
            base_v = env.unwrapped.V.copy()
            
            # Step with neutral action [0,0,0,0,0,0]
            # But first we manually perturb the variable i
            env.unwrapped.V[i] = min(env.unwrapped.Vmax[i], env.unwrapped.V[i] + 1)
            
            # Perform a step with 0 investment
            obs, reward, done, truncated, info = env.step(np.array([0, 28, 0, 0, 0, 0])) # Note: 28 is neutral for Production (index 1 is shifted by Amin)
            
            new_v = env.unwrapped.V
            impact_matrix[i] = (new_v[:8] - base_v[:8])

    print("\nImpact Matrix (Rows: Change in X, Cols: Effect on Y):")
    print("       " + " ".join([v[:3] for v in variables]))
    for idx, row in enumerate(impact_matrix):
        row_str = " ".join([f"{val:3.0f}" for val in row])
        print(f"{variables[idx][:6]:6}: {row_str}")

    # Calculate Active/Passive scores (Vester's method)
    active_score = np.sum(np.abs(impact_matrix), axis=1) # How much X affects others
    passive_score = np.sum(np.abs(impact_matrix), axis=0) # How much X is affected by others
    
    print("\n--- Systemic Role Analysis ---")
    for i in range(8):
        role = "Critical" if active_score[i] > 5 and passive_score[i] > 5 else "Active" if active_score[i] > 5 else "Reactive"
        print(f"{variables[i]:18} | Active: {active_score[i]:4.1f} | Passive: {passive_score[i]:4.1f} | Role: {role}")

if __name__ == "__main__":
    sensitivity_analysis()

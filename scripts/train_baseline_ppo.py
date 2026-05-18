import gymnasium as gym
import sys
import os
from unittest.mock import MagicMock

# Mock pygame before importing the environment
mock_pygame = MagicMock()
sys.modules["pygame"] = mock_pygame

# Ensure the oekolopoly_v2 repo is in the path
repo_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2"
sys.path.append(repo_path)

# Import the package to register the environment
import oekolopoly.oekolopoly
from stable_baselines3 import PPO
from stable_baselines3.common.evaluation import evaluate_policy

def train_baseline():
    print("--- Starting Baseline Training: PPO Agent (Graphics Mocked) ---")
    
    # Create the environment
    # We use a dummy render mode since we are mocking pygame
    env = gym.make("Oekolopoly-v2")
    
    # Initialize the PPO model
    model = PPO("MlpPolicy", env, verbose=1)
    
    # Train the agent
    total_timesteps = 100000
    print(f"Training for {total_timesteps} steps...")
    model.learn(total_timesteps=total_timesteps)
    
    # Save the model
    save_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2\trained_agents\baseline_ppo_100k"
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    model.save(save_path)
    print(f"Model saved to {save_path}")
    
    # Evaluate the agent
    print("Evaluating baseline agent...")
    mean_reward, std_reward = evaluate_policy(model, env, n_eval_episodes=10)
    print(f"Mean Reward: {mean_reward} +/- {std_reward}")

if __name__ == "__main__":
    train_baseline()

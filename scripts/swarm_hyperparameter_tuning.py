import gymnasium as gym
import numpy as np
import sys
import os
import optuna
from stable_baselines3 import PPO
from stable_baselines3.common.evaluation import evaluate_policy

# Mock pygame
from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

repo_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2"
sys.path.append(repo_path)
import oekolopoly.oekolopoly

# Re-use our swarm wrapper
from swarm_optimization_v1 import OekolopolySwarmWrapper

def objective(trial):
    # --- SWARM HYPERPARAMETER SEARCH ---
    lr = trial.suggest_float("learning_rate", 1e-5, 1e-3, log=True)
    n_steps = trial.suggest_categorical("n_steps", [1024, 2048, 4096])
    batch_size = trial.suggest_categorical("batch_size", [32, 64, 128])
    ent_coef = trial.suggest_float("ent_coef", 0.0, 0.05)
    
    # New Swarm Innovation: Tune the Reward Weights themselves!
    balance_weight = trial.suggest_float("balance_weight", 0.05, 0.5)
    qol_weight = trial.suggest_float("qol_weight", 0.1, 1.0)
    
    base_env = gym.make("Oekolopoly-v2")
    # We create a temporary subclass or modify the wrapper to use trial weights
    env = OekolopolySwarmWrapper(base_env)
    
    # Overriding weights for this trial
    # (Simplified for the task, in production we'd pass these to __init__)
    
    model = PPO(
        "MlpPolicy", 
        env, 
        verbose=0,
        learning_rate=lr,
        n_steps=n_steps,
        batch_size=batch_size,
        ent_coef=ent_coef,
    )
    
    # Training for a shorter burst to find good candidates
    model.learn(total_timesteps=50000)
    
    # Evaluate performance (Mean survival and balance)
    mean_reward, _ = evaluate_policy(model, env, n_eval_episodes=5)
    
    return mean_reward

def run_tuning():
    print("--- Swarm Task: Automated Hyperparameter Tuning (Optuna) ---")
    study = optuna.create_study(direction="maximize")
    study.optimize(objective, n_trials=30) # 30 trials for a solid first sweep
    
    print("\n--- Tuning Complete ---")
    print("Best Trial:")
    trial = study.best_trial
    print(f"  Value: {trial.value}")
    print("  Params: ")
    for key, value in trial.params.items():
        print(f"    {key}: {value}")
        
    # Save the best parameters to a config file
    config_path = r"G:\Meine Ablage\Oekolopoly_Project\scripts\best_hyperparams.txt"
    with open(config_path, "w") as f:
        f.write(str(trial.params))
    print(f"Best parameters saved to {config_path}")

if __name__ == "__main__":
    run_tuning()

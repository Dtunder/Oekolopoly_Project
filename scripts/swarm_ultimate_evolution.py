import gymnasium as gym
import optuna
import numpy as np
import sys
import os
import torch
import torch.nn as nn
from sb3_contrib import RecurrentPPO
from stable_baselines3 import PPO
from stable_baselines3.common.evaluation import evaluate_policy

# GLOBAL PATCH: Force torch to accept int64 as int for LSTM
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
from swarm_optimization_v1 import OekolopolySwarmWrapper

def objective(trial):
    arch_type = trial.suggest_categorical("arch_type", ["Standard", "Recurrent"])
    lr = trial.suggest_float("learning_rate", 5e-5, 5e-4, log=True)
    
    base_env = gym.make("Oekolopoly-v2")
    env = OekolopolySwarmWrapper(base_env)
    
    if arch_type == "Recurrent":
        hidden_size = int(trial.suggest_categorical("lstm_hidden_size", [128, 256]))
        n_layers = int(trial.suggest_int("n_lstm_layers", 1, 2))
        model = RecurrentPPO(
            "MlpLstmPolicy", env, verbose=0, learning_rate=lr,
            policy_kwargs=dict(lstm_hidden_size=hidden_size, n_lstm_layers=n_layers)
        )
    else:
        # Super-Deep MLP variant
        model = PPO("MlpPolicy", env, verbose=0, learning_rate=lr, 
                    policy_kwargs=dict(net_arch=[512, 512, 256, 128]))
    
    model.learn(total_timesteps=150000)
    mean_reward, _ = evaluate_policy(model, env, n_eval_episodes=5)
    
    with open(r"G:\Meine Ablage\Oekolopoly_Project\results\grand_tournament_log.txt", "a") as f:
        f.write(f"Trial {trial.number}: Type:{arch_type} Reward:{mean_reward:.2f}\n")
        
    return mean_reward

if __name__ == "__main__":
    study = optuna.create_study(direction="maximize")
    print("--- STARTING THE GRAND TOURNAMENT: PATCHED & STABILIZED ---")
    study.optimize(objective, n_trials=100, timeout=7*3600)
    
    with open(r"G:\Meine Ablage\Oekolopoly_Project\results\THE_ULTIMATE_DISCOVERY.txt", "w") as f:
        f.write(f"GLOBAL SOTA CONFIGURATION FOUND:\n{study.best_params}")

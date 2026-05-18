import gymnasium as gym
import numpy as np
import shap
import torch
import torch.nn as nn
import os
import sys
from sb3_contrib import RecurrentPPO
import matplotlib.pyplot as plt

# GLOBAL PATCH: Windows int64 fix
orig_lstm_init = nn.LSTM.__init__
def patched_lstm_init(self, input_size, *args, **kwargs):
    orig_lstm_init(self, int(input_size), *args, **kwargs)
nn.LSTM.__init__ = patched_lstm_init

# Mock pygame
from unittest.mock import MagicMock
sys.modules["pygame"] = MagicMock()

repo_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2"
scripts_path = r"G:\Meine Ablage\Oekolopoly_Project\scripts"
sys.path.append(repo_path)
sys.path.append(scripts_path)
import oekolopoly.oekolopoly
from swarm_optimization_v1 import OekolopolySwarmWrapper

VAR_NAMES = ["Sanitation", "Production", "Education", "QoL",
             "PopGrowth", "Environment", "Population", "Politics",
             "Round", "Points"]

def run_interpretability():
    print("--- PHASE 5: XAI ANALYSIS ---")

    # BUG FIX: Was loading PPO but we now use RecurrentPPO
    model_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2\trained_agents\oekolopoly_chaos_hardened"
    if not os.path.exists(model_path + ".zip"):
        model_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2\trained_agents\oekolopoly_ULTIMATE_champion_2m"

    base_env = gym.make("Oekolopoly-v2")
    env = OekolopolySwarmWrapper(base_env)

    # BUG FIX: Load with RecurrentPPO, not PPO
    model = RecurrentPPO.load(model_path, env=env)
    print(f"Model loaded from: {model_path}")

    # Collect observations from 5 full game episodes
    obs_list = []
    for ep in range(5):
        curr_obs, _ = env.reset()
        lstm_state = None
        done = False
        episode_start = np.array([True])
        while not done:
            obs_list.append(curr_obs.copy())
            action, lstm_state = model.predict(
                curr_obs, state=lstm_state,
                episode_start=episode_start,
                deterministic=True
            )
            curr_obs, _, done, _, _ = env.step(action)
            episode_start = np.array([done])

    X = np.array(obs_list)
    print(f"Collected {len(X)} observations for SHAP analysis.")

    # SHAP: wrap predict to return a scalar (first action dimension)
    # BUG FIX: SHAP needs a consistent 2D output, so we return action[0]
    def model_predict_scalar(data):
        results = []
        for row in data:
            action, _ = model.predict(row, deterministic=True)
            results.append(float(action[0]))
        return np.array(results)

    print("Running SHAP analysis (this may take a few minutes)...")
    background = X[:20]  # Use 20 samples as background
    explainer = shap.KernelExplainer(model_predict_scalar, background)
    shap_values = explainer.shap_values(X[:50], nsamples=100)

    # Save SHAP plot
    plt.figure(figsize=(12, 7))
    shap.summary_plot(
        shap_values, X[:50],
        feature_names=VAR_NAMES[:X.shape[1]],
        show=False,
        plot_type="bar"
    )
    plt.title("Kybernetien Super-Controller: Feature Importance (XAI)")
    plt.tight_layout()

    output_path = r"G:\Meine Ablage\Oekolopoly_Project\results\xai_logic_summary.png"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=150)
    print(f"XAI ANALYSIS COMPLETE. Logic map saved to {output_path}")

if __name__ == "__main__":
    run_interpretability()

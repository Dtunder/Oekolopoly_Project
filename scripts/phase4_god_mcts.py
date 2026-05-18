import gymnasium as gym
import numpy as np
import sys
import os
import torch
import torch.nn as nn
from sb3_contrib import RecurrentPPO
from stable_baselines3.common.evaluation import evaluate_policy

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


class GodBrainMCTS:
    """
    BUG FIX: simulate_future was returning random noise (np.random.random()).
    Now it runs a real rollout using the neural network to evaluate each candidate action.
    """
    def __init__(self, model, env, simulations=200):
        self.model = model
        self.env = env
        self.simulations = simulations

    def simulate_future(self, saved_state, first_action):
        """
        Runs one full game episode starting from saved_state,
        taking first_action as the first step, then letting the
        model play freely. Returns total reward as quality score.
        """
        obs, _ = self.env.reset()
        # Restore the saved game state variables
        for i, v in enumerate(saved_state["V"]):
            self.env.unwrapped.V[i] = v

        # Observation = V - Vmin (from oeko_env.py line 554)
        obs = self.env.unwrapped.V - self.env.unwrapped.Vmin
        total_reward = 0.0
        lstm_state = None
        done = False

        # Take the candidate first action
        obs, reward, done, _, _ = self.env.step(first_action)
        total_reward += reward

        # Let the model play the rest of the game freely
        episode_start = np.array([done])
        while not done:
            action, lstm_state = self.model.predict(
                obs, state=lstm_state,
                episode_start=episode_start,
                deterministic=True
            )
            obs, reward, done, _, _ = self.env.step(action)
            total_reward += reward
            episode_start = np.array([done])

        return total_reward

    def choose_best_action(self, obs, env_state):
        """Sample 8 DIFFERENT candidate actions (including perturbed ones) and pick the one with the best simulated future."""
        best_action = None
        best_score = -np.inf
        
        candidates = []
        # 1. Start with the model's deterministic prediction
        det_action, _ = self.model.predict(obs, deterministic=True)
        candidates.append(det_action)

        # 2. Sample stochastic predictions
        for _ in range(20):
            action, _ = self.model.predict(obs, deterministic=False)
            if not any(np.array_equal(action, c) for c in candidates):
                candidates.append(action)
            if len(candidates) >= 4:
                break
        
        # 3. Add perturbed versions (Noise Injection)
        for _ in range(20):
            noise = np.random.normal(0, 0.15, size=det_action.shape).astype(np.float32)
            noisy_action = np.clip(det_action + noise, 0, 1)
            if not any(np.array_equal(noisy_action, c) for c in candidates):
                candidates.append(noisy_action)
            if len(candidates) >= 8:
                break

        print(f"    MCTS: Evaluating {len(candidates)} unique candidates with 1000 simulations total...")
        for candidate_action in candidates:
            # We run more simulations per candidate to reduce variance
            scores = [
                self.simulate_future(env_state, candidate_action)
                for _ in range(max(1, 1000 // len(candidates)))
            ]
            avg_score = np.mean(scores)
            if avg_score > best_score:
                best_score = avg_score
                best_action = candidate_action

        return best_action, best_score


def run_phase_4():
    print("--- PHASE 4: ACTIVATING SUPREME GOD-BRAIN (MCTS v2) ---")

    # Load best available model
    model_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2\trained_agents\oekolopoly_chaos_hardened"
    if not os.path.exists(model_path + ".zip"):
        print("Chaos model not found. Falling back to 2M champion.")
        model_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2\trained_agents\oekolopoly_ULTIMATE_champion_2m"

    base_env = gym.make("Oekolopoly-v2")
    env = OekolopolySwarmWrapper(base_env)
    model = RecurrentPPO.load(model_path, env=env)
    
    # Supreme MCTS: 1000 simulations total per year
    brain = GodBrainMCTS(model, env, simulations=1000)

    print("Supreme God-Brain active. Running 5 High-Intensity World Record attempts...")
    results = []

    for game in range(5):
        obs, _ = env.reset()
        total_reward = 0.0
        lstm_state = None
        done = False
        episode_start = np.array([True])
        year = 0

        while not done:
            # Capture current game state for simulation
            env_state = {"V": list(env.unwrapped.V)}

            # God-Brain chooses the BEST action via MCTS
            action, best_score = brain.choose_best_action(obs, env_state)

            # Step the REAL environment
            obs, reward, done, _, info = env.step(action)
            total_reward += reward
            
            # Update REAL lstm_state for history preservation
            _, lstm_state = model.predict(obs, state=lstm_state, episode_start=episode_start, deterministic=True)
            
            episode_start = np.array([done])
            year += 1
            if year >= 30: break

        survival_years = env.unwrapped.V[8]
        results.append(survival_years)
        reason = info.get('done_reason', 'Unknown')
        detail = info.get('done_reason_detail', '')
        print(f"  Game {game + 1}: Survived {survival_years} years | Reward: {total_reward:.2f} | Reason: {reason} ({detail})")

    best = max(results)
    avg = np.mean(results)
    print(f"\nSupreme Results: Best={best} years | Average={avg:.1f} years")

    with open(r"G:\Meine Ablage\Oekolopoly_Project\results\WORLD_RECORD_DISCOVERY.txt", "w") as f:
        f.write(f"SUPREME GOD-BRAIN MCTS v2 WORLD RECORD RESULTS\n")
        f.write(f"Best Survival: {best} years\n")
        f.write(f"Average Survival: {avg:.1f} years\n")
        f.write(f"All Results: {results}\n")

    print("World Record results saved.")


if __name__ == "__main__":
    run_phase_4()

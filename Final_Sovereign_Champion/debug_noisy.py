import os
import sys
import gymnasium as gym
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(ROOT)

from run_champion import SovereignGuardian

def debug_noisy_start():
    env = gym.make('Oekolopoly-v2')
    obs, _ = env.reset()
    V = env.unwrapped.V
    
    # Inject noise that likely causes issues
    print(f"Original V: {V}")
    V[1] += 2 # More Production
    V[5] += 2 # More Env Damage
    V[6] += 2 # More Population
    print(f"Noisy V: {V}")
    
    guardian = SovereignGuardian(env)
    # Check candidates
    avail = int(V[9])
    print(f"Available AP: {avail}")
    
    act = guardian.get_final_action(None, avail)
    print(f"Chosen Action: {act}")
    
    # Step
    obs, rew, terminated, truncated, info = env.step(act)
    print(f"Step Result - Terminated: {terminated}, Truncated: {truncated}")
    if terminated or truncated:
        print(f"Reason: {info.get('done_reason')}")
        print(f"Detail: {info.get('done_reason_detail')}")
    print(f"V after step: {env.unwrapped.V}")

if __name__ == "__main__":
    debug_noisy_start()

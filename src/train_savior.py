import os
import gymnasium as gym
import numpy as np
from sb3_contrib import RecurrentPPO
from oeko_core.envs.oeko_env import OekoEnv
from wrappers import OekoActionBuilderWrapper
from curriculum_trainer import FlattenObservation, CurriculumWrapper

class AdversarialStartWrapper(gym.Wrapper):
    def __init__(self, env):
        super().__init__(env)
        # Pre-Crash State: Round 14, AP=34 (extremely high/dangerous)
        # Indices: San=0, Prod=1, Edu=2, QoL=3, PopG=4, Env=5, Pop=6, Pol=7, Round=8, AP=9
        self.pre_crash_v = np.array([12, 28, 15, 8, 20, 10, 20, 8, 14, 34], dtype=int)

    def reset(self, **kwargs):
        options = kwargs.get("options") or {}
        options["v"] = self.pre_crash_v
        kwargs["options"] = options
        return self.env.reset(**kwargs)

def make_env_adversarial():
    env = OekoEnv()
    env = OekoActionBuilderWrapper(env)
    env = FlattenObservation(env)
    env = AdversarialStartWrapper(env)
    return env

def make_vec_env_adversarial(n_envs=8):
    from stable_baselines3.common.env_util import make_vec_env
    from stable_baselines3.common.vec_env import DummyVecEnv
    return make_vec_env(lambda: make_env_adversarial(), n_envs=n_envs, vec_env_cls=DummyVecEnv)

def make_env_round0():
    env = OekoEnv()
    env = OekoActionBuilderWrapper(env)
    env = FlattenObservation(env)
    env = CurriculumWrapper(env, start_round=0)
    return env

def make_vec_env_round0(n_envs=8):
    from stable_baselines3.common.env_util import make_vec_env
    from stable_baselines3.common.vec_env import DummyVecEnv
    return make_vec_env(lambda: make_env_round0(), n_envs=n_envs, vec_env_cls=DummyVecEnv)

def main():
    os.makedirs("brain", exist_ok=True)

    # --- Phase 1: Adversarial Start (Pre-Crash) ---
    phase1_path = "brain/savior_phase1.zip"
    if not os.path.exists(phase1_path):
        print("Starting Phase 1: Training 200k steps with adversarial start (Pre-Crash state)")
        env_phase1 = make_vec_env_adversarial(n_envs=16)
        model_phase1 = RecurrentPPO("MlpLstmPolicy", env_phase1, verbose=1, n_steps=128, batch_size=256, n_epochs=3)
        model_phase1.learn(total_timesteps=200_000)
        model_phase1.save(phase1_path)
        print(f"Phase 1 complete. Saved to {phase1_path}")
    else:
        print("Phase 1 already complete. Skipping.")

    # --- Phase 2: Start from Round 0 ---
    final_path = "brain/curriculum_savior.zip"
    if not os.path.exists(final_path):
        print("Starting Phase 2: Training 200k steps from Round 0")
        env_phase2 = make_vec_env_round0(n_envs=16)
        model_phase2 = RecurrentPPO.load(phase1_path, env=env_phase2)
        model_phase2.n_epochs = 3
        model_phase2.learn(total_timesteps=200_000)
        model_phase2.save(final_path)
        print(f"Phase 2 complete. Saved to {final_path}")
    else:
        print("Phase 2 already complete. Skipping.")

if __name__ == "__main__":
    main()

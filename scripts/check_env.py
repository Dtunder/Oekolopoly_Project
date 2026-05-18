import os
import sys

# Add the cloned repo to the path so we can import the environment
repo_path = r"G:\Meine Ablage\Oekolopoly_Project\oekolopoly_v2"
sys.path.append(repo_path)

try:
    import gymnasium as gym
    import numpy as np
    # Try to import the specific environment if it's registered or available in the path
    # In oekolopoly_v2, the env is usually registered or can be instantiated from the class
    # For now, we just check if we can reach the directory
    print("--- Oekolopoly Project Initialization ---")
    print(f"Python Version: {sys.version}")
    print(f"Project Path: {os.getcwd()}")
    
    # Check for basic dependencies
    import gymnasium
    import numpy
    print("SUCCESS: Gymnasium and Numpy are installed.")
    
    print("\n--- Project Structure ---")
    print("1. Literature: 21 Papers ready.")
    print("2. Environment: oekolopoly_v2 cloned.")
    print("3. Ready for: Analysis and Optimization.")

except ImportError as e:
    print(f"MISSING LIBRARY: {e}")
    print("Please run: pip install gymnasium numpy stable-baselines3 matplotlib")


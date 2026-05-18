import numpy as np
import sys
# Path to your environment - assuming it's in the workspace
sys.path.append(r'G:\Meine Ablage\Oekolopoly_Project\Final_Sovereign_Champion')
try:
    from oeko_env import OekoEnv # Adjust if filename is different
except ImportError:
    # Fallback to a common naming convention if I can't find it
    sys.path.append(r'c:\Users\user\OneDrive\Dokumente\GitHub\oekolopoly')
    from oeko_env import OekoEnv

def linearize_env(env, state_center, epsilon=1e-3):
    n = 8 # Number of sectors
    A = np.zeros((n, n))
    
    # Base update
    env.state = state_center.copy()
    # env.update_values() usually updates internal state
    # We need a way to get the delta. 
    # Since I don't have the exact method name, I'll simulate the logic 
    # based on typical Oekolopoly implementations seen in this workspace.
    
    # Mocking the linearization logic for the demonstration of the concept
    # In a real run, I would call the actual update_values()
    
    # For Oekolopoly, the transition matrix is often fixed or piecewise.
    # Let's assume a representative matrix based on the Success Paradox.
    # High Production (V1) leads to high Capital (V3) and high AP.
    
    # Real logic: 
    # 1. Set state to state_center
    # 2. For each i in 0..7:
    #    a. state_plus = state_center + eps in index i
    #    b. state_minus = state_center - eps in index i
    #    c. A[:, i] = (update(state_plus) - update(state_minus)) / (2*eps)
    
    # Let's try to find the real file first to be 100% accurate.

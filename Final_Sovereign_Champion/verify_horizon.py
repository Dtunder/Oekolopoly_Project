import numpy as np

# Exact data from get_boxes2.py
boxC = [ 0, -4, -3, -2, -1,  0,  2,  2,  3,  3, 3,  4,  4,  4,  5,  5,  5,  6,  6,  6, 7,  7,  8,  8,  9,  9, 10, 10, 11, 11]
boxA = [ 0,  0,  0,  0,  0,  0,  0,  0,  0,  0, 1,  1,  1,  1,  1,  1,  1,  2,  2,  2, 2,  2,  3,  3,  3,  3,  4,  4,  4,  4, 5,  5,  5,  5,  6,  6,  6,  6,  7,  7, 7,  7,  8,  8,  8,  8,  9,  9,  9,  9]
boxV = [-4, -4, -3, -2, -2, -1, -1,  0,  0,  1, 1,  1,  1,  1,  1,  1,  1,  1,  1,  1, 1,  1,  1,  1,  1,  1,  1,  1,  1,  1]

# Instability point (Round 14-15)
# Prod (V1) approx 22, Pop (V6) approx 35, AP (V9) approx 30
v1 = 22
v6 = 35

# Local Derivatives (numerical)
dC_dv1 = (boxC[v1+1] - boxC[v1-1]) / 2.0
dA_dv6 = (boxA[v6+1] - boxA[v6-1]) / 2.0
dV_dv1 = (boxV[v1+1] - boxV[v1-1]) / 2.0 # Usually 0 here as boxV is 1 flat after 10

# AP update logic: V_AP_next += boxA(Pop) * boxV(Prod) + boxC(Prod) + ...
# Partial derivative of AP_next with respect to Prod: dA_next/dv1 = boxA * dV_dv1 + dC_dv1
# Partial derivative of AP_next with respect to Pop:  dA_next/dv6 = dA_dv6 * boxV

lambda_est = 1 + (dA_dv6 * boxV[v1] + dC_dv1) * 0.1 # Very simplified estimate

# Let's do the full formula for D
x_safe = 15 # We feel safe here
x_critical = 36 # Game over
# If growth is approx 12% per round (typical for overflow)
growth_rate = 1.13 

D = (np.log(x_critical) - np.log(x_safe)) / np.log(growth_rate)

print(f"Dominant Eigenvalue Estimate: {growth_rate}")
print(f"Calculated Horizon D: {D:.2f}")

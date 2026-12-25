
# Practical 20: Bayesian Network - Burglary Alarm Problem

from itertools import product

# Prior probabilities
pB = {True: 0.001, False: 0.999}
pE = {True: 0.002, False: 0.998}

# Probability of Alarm
def alarm_prob(a, b, e):
    prob = 0.95 if b and e else 0.94 if b else 0.29 if e else 0.001
    return prob if a else 1 - prob

# Probability of John calling
def john_prob(j, a):
    prob = 0.90 if a else 0.05
    return prob if j else 1 - prob

# Probability of Mary calling
def mary_prob(m, a):
    prob = 0.70 if a else 0.01
    return prob if m else 1 - prob

# Calculate joint and posterior probabilities
joint = 0
burglary_joint = 0

for b, e, a in product([True, False], repeat=3):

    probability = (
        pB[b] * pE[e] *
        alarm_prob(a, b, e) *
        john_prob(True, a) *
        mary_prob(True, a)
    )

    joint += probability

    if b:
        burglary_joint += probability

posterior = burglary_joint / joint

# Display results
print("Bayesian Network - Burglary Alarm")
print("P(John and Mary Call):", round(joint, 6))
print("P(Burglary, John and Mary):",
      round(burglary_joint, 6))
print("P(Burglary | John and Mary Call):",
      round(posterior, 4))
print("Posterior Probability:",
      round(posterior * 100, 2), "%")

# Output:
# Bayesian Network - Burglary Alarm
# P(John and Mary Call): 0.002084
# P(Burglary, John and Mary): 0.000592
# P(Burglary | John and Mary Call): 0.2842
# Posterior Probability: 28.42 %


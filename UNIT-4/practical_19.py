
# Practical 19: Bayes' Theorem in Diagnostic Scenario

# Given probabilities
p_disease = 0.01
p_no_disease = 1 - p_disease

p_positive_given_disease = 0.99
p_positive_given_no_disease = 0.05

# Conditional probability
p_positive = (
    p_positive_given_disease * p_disease
    + p_positive_given_no_disease * p_no_disease
)

# Bayes' Theorem: Posterior probability
p_disease_given_positive = (
    p_positive_given_disease * p_disease
) / p_positive

# Display results
print("Bayes' Theorem - Diagnostic Scenario")

print("P(Positive | Disease):",
      p_positive_given_disease)

print("P(Positive):", round(p_positive, 4))

print("P(Disease | Positive):",
      round(p_disease_given_positive, 4))

print("Posterior Probability:",
      round(p_disease_given_positive * 100, 2), "%")

# Output:
# Bayes' Theorem - Diagnostic Scenario
# P(Positive | Disease): 0.99
# P(Positive): 0.0594
# P(Disease | Positive): 0.1667
# Posterior Probability: 16.67 %


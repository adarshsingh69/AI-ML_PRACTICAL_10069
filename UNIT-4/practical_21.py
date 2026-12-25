
# Practical 21: Uncertain Reasoning

# Confidence values of observations
observations = {
    "fever": 0.9,
    "cough": 0.8,
    "body_pain": 0.7,
    "sneezing": 0.8,
    "itchy_eyes": 0.6
}

# Rules with probability weights
rules = {
    "Flu": {
        "fever": 0.4,
        "cough": 0.3,
        "body_pain": 0.3
    },
    "Allergy": {
        "sneezing": 0.5,
        "itchy_eyes": 0.5
    }
}

# Calculate confidence score
def calculate_confidence(rule):
    total = 0
    weight_sum = 0

    for symptom, weight in rule.items():
        total += observations[symptom] * weight
        weight_sum += weight

    return total / weight_sum

# Display results
print("Uncertain Reasoning System")

results = {}

for condition, rule in rules.items():
    confidence = calculate_confidence(rule)
    results[condition] = confidence

    print(condition, "Confidence:",
          round(confidence * 100, 2), "%")

# Find the most likely condition
best_condition = max(results, key=results.get)

print("Most Likely Condition:", best_condition)

# Output:
# Uncertain Reasoning System
# Flu Confidence: 81.0 %
# Allergy Confidence: 70.0 %
# Most Likely Condition: Flu


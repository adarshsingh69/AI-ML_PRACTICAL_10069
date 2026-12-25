
# Practical 30: Loan Approval Classification

from sklearn.metrics import precision_score, recall_score, f1_score

# Applicant data: Income, Credit Score
applicants = [
    [50000, 750],
    [25000, 550],
    [60000, 800],
    [30000, 600],
    [45000, 700],
    [20000, 500]
]

# Actual loan approval (1 = Approved, 0 = Rejected)
actual = [1, 0, 1, 0, 1, 0]

# Rule-based classification
predicted = []

for income, credit_score in applicants:

    if income >= 40000 and credit_score >= 700:
        predicted.append(1)
    else:
        predicted.append(0)

# Calculate evaluation metrics
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)
f1 = f1_score(actual, predicted)

# Display results
print("Loan Approval Classification")
print("Predicted Results:", predicted)

print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1-Score:", round(f1, 2))

# Output:
# Loan Approval Classification
# Predicted Results: [1, 0, 1, 0, 1, 0]
# Precision: 1.0
# Recall: 1.0
# F1-Score: 1.0


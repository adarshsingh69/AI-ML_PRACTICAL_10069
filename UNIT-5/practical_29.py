
# Practical 29: Confusion Matrix and Accuracy

from sklearn.metrics import confusion_matrix, accuracy_score

# Actual values
actual = [1, 1, 0, 0, 1, 0, 1, 0]

# Predicted values
predicted = [1, 1, 0, 1, 1, 0, 0, 0]

# Calculate confusion matrix
cm = confusion_matrix(actual, predicted)

# Extract TP, TN, FP, FN
TN, FP, FN, TP = cm.ravel()

# Calculate accuracy
accuracy = accuracy_score(actual, predicted)

# Display results
print("Confusion Matrix:")
print(cm)

print("\nTrue Positive (TP):", TP)
print("True Negative (TN):", TN)
print("False Positive (FP):", FP)
print("False Negative (FN):", FN)

print("Accuracy:", round(accuracy * 100, 2), "%")

# Output:
# Confusion Matrix:
# [[3 1]
#  [1 3]]
#
# True Positive (TP): 3
# True Negative (TN): 3
# False Positive (FP): 1
# False Negative (FN): 1
# Accuracy: 75.0 %



# Practical 25: Naive Bayes Classifier

from sklearn.naive_bayes import GaussianNB
import numpy as np

# Training dataset
X = np.array([
    [1, 20],
    [2, 25],
    [3, 30],
    [6, 60],
    [7, 65],
    [8, 70]
])

# Labels: 0 = Fail, 1 = Pass
y = np.array([0, 0, 0, 1, 1, 1])

# Create Naive Bayes model
model = GaussianNB()

# Train the model
model.fit(X, y)

# New student data
new_student = np.array([[7, 68]])

# Predict result
prediction = model.predict(new_student)

print("Naive Bayes Classification")

if prediction[0] == 1:
    print("Prediction: Pass")
else:
    print("Prediction: Fail")

# Output:
# Naive Bayes Classification
# Prediction: Pass


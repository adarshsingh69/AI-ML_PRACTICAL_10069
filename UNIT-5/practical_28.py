
# Practical 28: Bias-Variance Tradeoff

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Generate sample dataset
X, y = make_moons(n_samples=200, noise=0.25, random_state=42)

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, random_state=42
)

# Test different model complexities
depths = [1, 2, 5, None]

print("Bias-Variance Tradeoff")
print("----------------------")

for depth in depths:

    model = DecisionTreeClassifier(
        max_depth=depth, random_state=42
    )

    # Train the model
    model.fit(X_train, y_train)

    # Calculate accuracy
    train_accuracy = accuracy_score(
        y_train, model.predict(X_train)
    )

    test_accuracy = accuracy_score(
        y_test, model.predict(X_test)
    )

    print("\nTree Depth:", depth)
    print("Training Accuracy:", round(train_accuracy, 3))
    print("Testing Accuracy:", round(test_accuracy, 3))

# Output:
# Bias-Variance Tradeoff
# ----------------------
#
# Tree Depth: 1
# Training Accuracy: 0.836
# Testing Accuracy: 0.817
#
# Tree Depth: 2
# Training Accuracy: 0.9
# Testing Accuracy: 0.883
#
# Tree Depth: 5
# Training Accuracy: 0.986
# Testing Accuracy: 0.917
#
# Tree Depth: None
# Training Accuracy: 1.0
# Testing Accuracy: 0.917


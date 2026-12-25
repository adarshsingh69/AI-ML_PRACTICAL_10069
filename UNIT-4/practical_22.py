
# Practical 22: Weather Prediction Using Bayesian Reasoning

# Sample weather dataset
data = [
    ("Hot", "Normal", "Sunny"),
    ("Hot", "Normal", "Sunny"),
    ("Hot", "Normal", "Sunny"),
    ("Hot", "High", "Sunny"),
    ("Cool", "Normal", "Sunny"),
    ("Cool", "Normal", "Sunny"),

    ("Hot", "High", "Rainy"),
    ("Hot", "High", "Rainy"),
    ("Hot", "High", "Rainy"),
    ("Cool", "High", "Rainy"),
    ("Cool", "High", "Rainy"),
    ("Cool", "Normal", "Rainy")
]

# Given observations
temperature = "Hot"
humidity = "High"

# Find weather probabilities
weather_types = ["Sunny", "Rainy"]
results = {}

for weather in weather_types:

    records = [row for row in data if row[2] == weather]

    prior = len(records) / len(data)

    temp_prob = sum(
        1 for row in records if row[0] == temperature
    ) / len(records)

    humidity_prob = sum(
        1 for row in records if row[1] == humidity
    ) / len(records)

    results[weather] = prior * temp_prob * humidity_prob

# Calculate posterior probabilities
total = sum(results.values())

print("Weather Prediction Using Bayesian Reasoning")

for weather in weather_types:
    probability = results[weather] / total
    print(weather, "Probability:",
          round(probability * 100, 2), "%")

prediction = max(results, key=results.get)

print("Predicted Weather:", prediction)

# Output:
# Weather Prediction Using Bayesian Reasoning
# Sunny Probability: 21.05 %
# Rainy Probability: 78.95 %
# Predicted Weather: Rainy


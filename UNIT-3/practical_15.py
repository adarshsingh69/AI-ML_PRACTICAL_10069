
# Practical 15: Resolution Principle and Unification

# Knowledge Base
facts = [
    ("human", "socrates"),
]

rules = [
    ("mortal", "X", "human", "X")
]

# Unification Function
def unify(x, y):
    if x == y:
        return True
    if x == "X":
        return True
    return False

# Resolution Function
def resolution(person):
    for fact, value in facts:
        if fact == "human" and unify("X", value):
            for conclusion, variable, condition, target in rules:
                if condition == fact and unify(variable, person):
                    return conclusion + "(" + person + ")"

    return "Not Proved"

# Main Program
print("Resolution and Unification")

result = resolution("socrates")

print("Query: Is Socrates mortal?")
print("Result:", result)

# Output
# Resolution and Unification
# Query: Is Socrates mortal?
# Result: mortal(socrates)


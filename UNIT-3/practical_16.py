
# Practical 16: Semantic Network and Forward Chaining

# 1. Semantic Network
knowledge = {
    "Dog": {"is_a": "Animal", "has": "Four Legs"},
    "Cat": {"is_a": "Animal", "has": "Four Legs"},
    "Animal": {"needs": "Food"}
}

# 2. Display Semantic Network
print("Semantic Network:")

for entity, relations in knowledge.items():
    for relation, value in relations.items():
        print(entity, relation, value)

# 3. Forward Chaining Rules
facts = ["Dog"]

rules = [
    ("Dog", "Animal"),
    ("Animal", "Needs Food")
]

# 4. Forward Chaining
def forward_chaining(facts, rules):
    new_facts = True

    while new_facts:
        new_facts = False

        for condition, conclusion in rules:
            if condition in facts and conclusion not in facts:
                facts.append(conclusion)
                new_facts = True

    return facts

# 5. Main Program
result = forward_chaining(facts, rules)

print("\nInferred Facts:")
for fact in result:
    print(fact)

# Output
# Semantic Network:
# Dog is_a Animal
# Dog has Four Legs
# Cat is_a Animal
# Cat has Four Legs
# Animal needs Food
#
# Inferred Facts:
# Dog
# Animal
# Needs Food


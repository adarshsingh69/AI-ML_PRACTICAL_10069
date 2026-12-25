
# Practical 17: Legal Eligibility Checker

# 1. Input Details
age = 20
citizen = True

# 2. Eligibility Rules
def check_eligibility(age, citizen):

    print("Legal Eligibility Checker")
    print("Age:", age)

    # Voting Eligibility
    if age >= 18 and citizen:
        print("Voting: Eligible")
    else:
        print("Voting: Not Eligible")

    # Driving Eligibility
    if age >= 18:
        print("Driving: Eligible")
    else:
        print("Driving: Not Eligible")

    # Employment Eligibility
    if age >= 18:
        print("Employment: Eligible")
    else:
        print("Employment: Not Eligible")


# 3. Main Program
check_eligibility(age, citizen)


# Output
# Legal Eligibility Checker
# Age: 20
# Voting: Eligible
# Driving: Eligible
# Employment: Eligible


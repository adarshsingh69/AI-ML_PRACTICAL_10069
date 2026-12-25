
# Practical 18: Rule-Based Expert System for Fault Diagnosis

# 1. Input Symptoms
engine_not_starting = True
battery_weak = True
fuel_empty = False
engine_overheating = False

# 2. Fault Diagnosis Rules
def diagnose_fault():

    print("Vehicle Fault Diagnosis System")

    if engine_not_starting and battery_weak:
        print("Problem: Weak Battery")
        print("Solution: Recharge or Replace Battery")

    elif fuel_empty:
        print("Problem: Empty Fuel Tank")
        print("Solution: Refill Fuel Tank")

    elif engine_overheating:
        print("Problem: Engine Overheating")
        print("Solution: Check Coolant Level")

    else:
        print("Problem: Unknown")
        print("Solution: Contact a Mechanic")


# 3. Main Program
diagnose_fault()


# Output
# Vehicle Fault Diagnosis System
# Problem: Weak Battery
# Solution: Recharge or Replace Battery


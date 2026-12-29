# Ask for a weight in kg and print it in lb. Then ask for a weight in lb and print it in kg.
# 1 kg = 2.20462 lb
# Check: 70 kg = 154.32 lb, 150 lb = 68.04 kg
weight = float(input("Enter The weight in kg: "))
print(f"Weight in lb is {weight * 2.20462}")
weight = float(input("Enter The weight in lb: "))
print(f"Weight in kg is {weight / 2.20462}")


# Ask for the bill amount, tip percentage and number of people. Print the tip, the total and how much each person pays.
bill_amount = float(input("Enter the bill amount: "))
tip_percentage = float(input("Enter the tip percentage (e.g., 15 for 15%): "))
tip_amount = bill_amount * (tip_percentage / 100)
total_amount = bill_amount + tip_amount
num_people = int(input("Enter the number of people: "))
amount_per_person = total_amount / num_people
print(f"Tip: ${tip_amount:.2f}")
print(f"Total: ${total_amount:.2f}")
print(f"Amount per person: ${amount_per_person:.2f}")

# Store a bill of 1200, a tip of 10 percent and 4 people. Print the tip, the total and how much each person pays.
bill = 1200
tip_percentage = 10
people = 4

tip = bill * (tip_percentage / 100)
total = bill + tip
per_person = total / people
print("Tip:", tip)
print("Total:", total)
print("Per Person:", per_person)

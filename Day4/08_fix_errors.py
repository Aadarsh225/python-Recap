# Type the broken code below, run it, and fix one error at a time. Write a comment beside each fix saying what was wrong.
# Test it with age 22 and height 1.75. The last two lines should print:
# Next year you will be 23
# Your height is 1.75
#
# age = input("Age: ")
# height = int(input("Height in metres: "))
# print("Next year you will be " + age + 1)
# print("Your height is " + height)

# FIXED CODE
age = int(input("Age: "))  # Fixed: Convert age to int for arithmetic operation
height = float(input("Height in metres: "))  # Fixed: Convert height to float for
# Fixed: Convert height to float for proper representation
print("Next year you will be " + str(age + 1))  # Fixed: Convert the result of age + 1 to string for concatenation
print("Your height is " + str(height))  # Fixed: Convert height to string for concatenation


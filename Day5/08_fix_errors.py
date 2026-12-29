# Type the broken code below, run it, and fix one error at a time. Write a comment beside each fix saying what was wrong.
# Test it with 100. The last two lines should print:
# Fahrenheit: 212.0
# Back to Celsius: 100.0
#
# celsius = input("Celsius: ")
# fahrenheit = celsius * 9 / 5 + 32
# print("Fahrenheit: " + fahrenheit)
# back = fahrenheit - 32 * 5 / 9
# print("Back to Celsius:", Back)

# FIXED CODE    
celsius = float(input("Celsius: "))  # Fixed: Convert input to float for arithmetic operation
fahrenheit = celsius * 9 / 5 + 32
print("Fahrenheit: " + str(fahrenheit))  # Fixed: Convert fahrenheit to string for concatenation
back = (fahrenheit - 32) * 5 / 9  # Fixed: Added parentheses to ensure correct order of operations
print("Back to Celsius:", back)  # Fixed: Corrected variable name to 'back' for printing


# Ask for a temperature in Celsius and print it in Fahrenheit. Then ask for one in Fahrenheit and print it in Celsius.
# F = C * 9 / 5 + 32
# Work out the Celsius formula yourself.
# Check: 100 C = 212.00 F, 98.6 F = 37.00 C

fahrenheit = float(input("Enter The temperature in Celsius: "))
print(f"Temperature in Fahrenheit is {fahrenheit * 9 / 5 + 32}")

celsius = float(input("Enter The temperature in Fahrenheit: "))
print(f"Temperature in Celsius is {(celsius - 32) * 5 / 9}")


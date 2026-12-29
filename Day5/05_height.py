# Ask for a height in cm and print it in feet and inches. Hint: use // and %.
# 1 inch = 2.54 cm, 1 foot = 12 inches
# Check: 175 cm = 5 feet 8.9 inches
height_cm = float(input("Enter The height in cm: "))
height_inch = height_cm / 2.54
feet = int(height_inch // 12)
inches = height_inch % 12
print(f"Height in feet and inches is {feet} feet {inches:.1f} inches")

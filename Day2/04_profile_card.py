# Store your name, age, height, city and whether you are a student in variables. Print them as a neat profile card with a border.
name = "Bruce"
age = 22
height = 5.9
city = "New York"
is_student = True

print("+" + "-"*30 + "+")
print(f"| Name: {name:<22} |")
print(f"| Age: {age:<23} |")
print(f"| Height: {height:<20} |")
print(f"| City: {city:<22} |")
print(f"| Student: {is_student:<18} |")
print("+" + "-"*30 + "+")
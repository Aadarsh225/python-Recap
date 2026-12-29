# Ask for a first name and a last name separately. Print the full name and the initials.
# Check: Bruce and Wayne gives Bruce Wayne and B.W.

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
full_name = first_name + " " + last_name
initials = first_name[0].upper() + "." + last_name[0].upper() + "."
print(f"Full name: {full_name}")
print(f"Initials: {initials}")

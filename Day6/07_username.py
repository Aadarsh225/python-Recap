# Ask for a first name, a last name and a birth year. Keep the year as a string.
# Make a username from the first 3 letters of the first name, the last 2 letters of the last name and the last 2 digits of the year.
# Check: Bruce, Wayne and 2004 gives Brune04

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
year = input("Enter your birth year: ")
username = first_name[:3] + last_name[-2:] + year[-2:]
print(f"Your username is: {username}")

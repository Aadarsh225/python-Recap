# Ask for a distance in km and print it in miles. Then ask for a distance in miles and print it in km.
# 1 km = 0.621371 miles
# Check: 10 km = 6.21 miles, 10 miles = 16.09 km
distance = float(input("Enter The distance you travelled"))
print(f"Distance in miles is {distance * 0.621371}")
distance = float(input("Enter The distance in miles: "))
print(f"Distance in km is {distance / 0.621371}")

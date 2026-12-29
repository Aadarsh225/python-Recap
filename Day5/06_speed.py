# Ask for a speed in km/h and print it in m/s.
# 1 km = 1000 metres, 1 hour = 3600 seconds
# Check: 72 km/h = 20.00 m/s
speed_kmh = float(input("Enter The speed in km/h: "))
speed_ms = speed_kmh * 1000 / 3600
print(f"Speed in m/s is {speed_ms:.2f}")


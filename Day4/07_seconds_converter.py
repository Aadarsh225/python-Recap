# Ask for a number of seconds. Print it as hours, minutes and seconds. Example: 3725 gives 1 hours 2 minutes 5 seconds.
seconds = int(input("Enter the number of seconds: "))
hours = seconds // 3600
remaining_seconds = seconds % 3600
minutes = remaining_seconds // 60
remaining_seconds = remaining_seconds % 60
print(f"{seconds} seconds is equal to {hours} hours, {minutes} minutes and {remaining_seconds} seconds.")


# Set date = "30-12-2026". Use split() to get the day, month and year, and print each on its own line.
# Then use join() to print the date as 30/12/2026.

date = "30-12-2026"
day, month, year = date.split("-")
print(day)
print(month)
print(year)
new_date = "/".join([day, month, year])
print(new_date)
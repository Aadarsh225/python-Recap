# Ask for an amount in your currency and the exchange rate for 1 US dollar. Print the amount in dollars.
# Check: amount 1000 and rate 80 gives 12.50 dollars
amount = float(input("Enter The amount in your currency: "))
rate = float(input("Enter The exchange rate for 1 US dollar: "))
print(f"Amount in dollars is {amount / rate:.2f}")


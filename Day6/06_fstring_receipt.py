# Ask for an item name, price and quantity. Use one f-string per line to print a receipt.
# Calculate the total inside the f-string and show it with 2 decimal places.
# Check: Pen, 12.5 and 3 gives a total of 37.50

item_name = input("Enter the item name: ")
price = float(input("Enter the price of the item: "))
quantity = int(input("Enter the quantity: "))
total = price * quantity

print(f"Item: {item_name}")
print(f"Price: {price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total: {total:.2f}")


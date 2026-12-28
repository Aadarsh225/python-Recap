# Ask for an item name, its price (can be a decimal) and the quantity (a whole number). Print a small bill with the total cost.
item_name = input("Enter the item name: ")
item_price = float(input("Enter the item price: "))
item_quantity = int(input("Enter the item quantity: "))
total_cost = item_price * item_quantity
print(f"Item: {item_name}")
print(f"Price: ${item_price:.2f}")
print(f"Quantity: {item_quantity}")
print(f"Total Cost: ${total_cost:.2f}")

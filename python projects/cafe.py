# Menu dictionary with items and their prices
menu = {
    'Pizza': 250,
    'Pasta': 280,
    'Burger': 120,
    'Lasagna': 400,
    'Sandwich': 180,
    'Coffee': 150,
    'Shake': 200,
}

# Welcome message
print("Welcome To Aashka's Restaurant :)")

# Display menu with prices
print("Pizza: 250 Rs.\nPasta: 280 Rs.\nBurger: 120 Rs.\nLasagna: 400 Rs.\nSandwich: 180 Rs.\nCoffee: 150 Rs.\nShake: 200 Rs.")

# Initialize total amount
order_total = 0

# Take first order from user
item = input("What do you want to order?: ")
if item in menu:
    # Add item price to total if available
    order_total += menu[item]
    print(f"{item} has been added to your order")
else:
    # Notify if item is not available
    print(f"Ordered {item} is not available in our restaurant")

# Ask user if they want to order more
another_order = input("Do you want anything else? (yes/no): ")
if another_order.lower() == "yes":
    # Take second item order
    item_2 = input("Please order: ")  
    if item_2 in menu:
        # Add second item price to total
        order_total += menu[item_2] 
        print(f"{item_2} has been ordered")
    else:
        # Notify if second item is not available
        print(f"{item_2} is not available!")

# Display total amount to pay
print(f"Your total amount to pay: {order_total} Rs.")

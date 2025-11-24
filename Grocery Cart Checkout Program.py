# Grocery Cart Checkout Program

# Predefined dictionary of groceries with prices
groceries = {
    "apple": 0.99,
    "banana": 0.59,
    "bread": 2.49,
    "milk": 3.99,
    "eggs": 4.29,
    "cheese": 5.99,
    "chicken": 8.99,
    "rice": 6.49
}

# Dictionary to store cart items and quantities
cart = {}

# Shopping loop
while True:
    item_name = input("Enter item name (or 'checkout' to finish): ").lower()
    
    # Check if user wants to checkout
    if item_name == "checkout":
        break
    
    # Check if item exists
    if item_name not in groceries:
        print("Item not available")
        continue
    
    # Get quantity
    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Invalid quantity")
            continue
    except ValueError:
        print("Invalid quantity")
        continue
    
    # Add to cart
    if item_name in cart:
        cart[item_name] += quantity
    else:
        cart[item_name] = quantity

# Display final bill
print("\nFinal Bill:")
print("-" * 40)

total = 0
for item, quantity in cart.items():
    price = groceries[item]
    subtotal = price * quantity
    total += subtotal
    print(f"{item}: {quantity} x ${price:.2f} = ${subtotal:.2f}")

print("-" * 40)
print(f"Total: ${total:.2f}")
# Grocery Cart Checkout Program

## Overview
This is a simple command-line grocery shopping program that allows users to add items to a cart, specify quantities, and receive a final bill with itemized details.

## Features
- Predefined grocery items with fixed prices
- Interactive item selection
- Quantity input for each item
- Running cart that accumulates items
- Final bill display with subtotals and grand total
- Basic error handling for invalid inputs

## Available Items
The program comes with the following items:

| Item    | Price  |
|---------|--------|
| apple   | $0.99  |
| banana  | $0.59  |
| bread   | $2.49  |
| milk    | $3.99  |
| eggs    | $4.29  |
| cheese  | $5.99  |
| chicken | $8.99  |
| rice    | $6.49  |

## How to Run
1. Ensure you have Python installed (Python 3.x recommended)
2. Save the program as `grocery_cart.py`
3. Open your terminal/command prompt
4. Navigate to the directory containing the file
5. Run the command:
   ```
   python grocery_cart.py
   ```

## How to Use

### Step 1: Adding Items
When prompted, type the name of an item you want to purchase:
```
Enter item name (or 'checkout' to finish): milk
```

**Important:** Item names must be typed in lowercase exactly as listed above.

### Step 2: Entering Quantity
After entering a valid item name, you'll be asked for the quantity:
```
Enter quantity: 2
```

**Rules:**
- Quantity must be a positive number (greater than 0)
- Must be a whole number (no decimals)
- Invalid entries will show an error message

### Step 3: Continue Shopping
The program will return to the item selection prompt. You can:
- Add more items by typing their names
- Add the same item again (quantities will be added together)
- Type `checkout` when finished shopping

### Step 4: Checkout
When you're done shopping, type:
```
Enter item name (or 'checkout' to finish): checkout
```

### Step 5: View Your Bill
The program will display your final bill showing:
- Each item purchased
- Quantity of each item
- Unit price
- Subtotal for each item (quantity × price)
- Grand total for all items

## Example Usage

```
Enter item name (or 'checkout' to finish): milk
Enter quantity: 2
Enter item name (or 'checkout' to finish): bread
Enter quantity: 1
Enter item name (or 'checkout' to finish): eggs
Enter quantity: 3
Enter item name (or 'checkout' to finish): checkout

Final Bill:
----------------------------------------
milk: 2 x $3.99 = $7.98
bread: 1 x $2.49 = $2.49
eggs: 3 x $4.29 = $12.87
----------------------------------------
Total: $23.34
```

## Error Handling

### Invalid Item Name
If you enter an item that's not available:
```
Enter item name (or 'checkout' to finish): pizza
Item not available
```
The program will ask for another item.

### Invalid Quantity
If you enter an invalid quantity (non-numeric, negative, or zero):
```
Enter quantity: abc
Invalid quantity
```
or
```
Enter quantity: -5
Invalid quantity
```
The program will ask for the item name again.

### Adding Same Item Multiple Times
If you add the same item more than once, the quantities are combined:
```
Enter item name (or 'checkout' to finish): apple
Enter quantity: 3
Enter item name (or 'checkout' to finish): apple
Enter quantity: 2
Enter item name (or 'checkout' to finish): checkout

Final Bill:
----------------------------------------
apple: 5 x $0.99 = $4.95
----------------------------------------
Total: $4.95
```

## Program Structure

### Data Structures
- **groceries dictionary**: Stores item names (keys) and their prices (values)
- **cart dictionary**: Stores items added to cart (keys) and their quantities (values)

### Main Loop
The program uses a `while True` loop that continues until the user types "checkout".

### Input Validation
- Checks if entered item exists in the groceries dictionary
- Uses try-except to handle non-numeric quantity inputs
- Validates that quantity is positive

### Bill Calculation
- Iterates through cart items
- Calculates subtotal for each item (price × quantity)
- Accumulates grand total across all items
- Formats output with 2 decimal places for currency

## Skills Demonstrated
- **Dictionaries**: Using key-value pairs for data storage and lookup
- **Loops**: while loop for continuous input, for loop for iteration
- **Input**: Getting and processing user input
- **Math Operations**: Multiplication for subtotals, addition for total
- **Formatting**: String formatting with f-strings and .2f for decimal places
- **Error Handling**: try-except blocks and conditional validation

## Limitations
- Item names must be typed exactly as shown (lowercase)
- No way to remove items once added
- No way to modify quantities after adding (except by adding more)
- Cannot add items not in the predefined list
- No support for discounts or taxes

## Possible Enhancements
Future versions could include:
- Case-insensitive item names
- Ability to view cart before checkout
- Remove or modify items in cart
- Add new items dynamically
- Apply discounts or coupons
- Calculate sales tax
- Save receipts to file
- Show available items list during shopping

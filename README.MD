# Discount Calculator

This is a Python program that calculates the final price of an item after applying a discount, with comprehensive input validation and edge case handling.

## Features

- **Smart Discount Validation**: Only applies discounts between 20% and 100%
- **Input Validation**: Prevents negative prices, zero prices, and unrealistic discount percentages
- **User Confirmation**: Warns users for unusually high discounts (>80%) and requires confirmation
- **Error Handling**: Comprehensive validation with informative error messages
- **Formatted Output**: Currency formatting with thousands separators
- **Additional Insights**: Shows amount saved and special messages for great deals

## How It Works

### Enhanced `calculate_discount()` Function

```python
def calculate_discount(price, discount_percent):
    if 20 <= discount_percent <= 100:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price
```

Applies discounts between 20% and 100% (inclusive).

### Improved Input Validation

The program includes:
- While loops for continuous input until valid values are provided
- Validation for negative prices and zero prices
- Validation for discount percentages beyond 100%
- Confirmation prompts for unusually high discounts (>80%)
- Graceful handling of keyboard interrupts (Ctrl+C)

## Usage

### Running the Program

```bash
python discount_calculator.py
```

### Example Scenarios

**Example 1: Valid Discount (25%)**
```
Enter the original price of the item: KES: 1000
Enter the discount percentage (0-100): 25

Final Price after 25% discount: KES: 750.00
Amount Saved: KES: 250.00
```

**Example 2: Unrealistic Discount (150%) - Rejected**
```
Enter the discount percentage (0-100): 150
Error: Discount percentage cannot exceed 100%. Please try again.
```

**Example 3: High Discount (85%) - Requires Confirmation**
```
Enter the discount percentage (0-100): 85
Warning: 85.0% is a very high discount. Are you sure? (yes/no): yes

Great deal! You're saving 85.0% off the original price!
Final Price after 85% discount: KES: 150.00
```

**Example 4: Invalid Price Input**
```
Enter the original price of the item: KES: -50
Error: Price cannot be negative. Please try again.
```

## Edge Cases Handled

1. **Negative Prices**: Rejected with an error message
2. **Zero Prices**: Rejected (not meaningful for discount calculations)
3. **Negative Discounts**: Rejected with error message
4. **Discounts > 100%**: Rejected (mathematically impossible)
5. **Unusually High Discounts (>80%)**: Requires user confirmation
6. **Non-numeric Inputs**: Handled with specific error messages
7. **Keyboard Interrupts**: Graceful exit handling

## Validation Rules

- **Price**: Must be a positive number > 0
- **Discount Percentage**: Must be between 0 and 100
- **High Discount Warning**: Triggers for discounts > 80%
- **Input Types**: Must be valid numbers (floats or integers)

## Requirements

- Python 3.13 or higher
- No external dependencies

## File Structure

```
discount_calculator/
│
├── discount_calculator.py  # Enhanced Python script
└── README.md               # Updated documentation
```

## Error Prevention

The program prevents:
- Mathematical errors from invalid inputs
- Unrealistic business scenarios (100%+ discounts)
- User input mistakes with clear feedback
- Program crashes from unexpected inputs

## Key Improvements

1. **While Loops**: Continuous input until valid values are provided
2. **Range Validation**: Discounts must be between 0-100%
3. **Confirmation Prompt**: For discounts > 80% to prevent input errors
4. **Better Error Messages**: Specific guidance for each type of invalid input
5. **Currency Formatting**: Added thousands separators for better readability
6. **Additional Insights**: Shows amount saved and special messages for great deals
7. **Keyboard Interrupt Handling**: Graceful exit when the user presses Ctrl+C


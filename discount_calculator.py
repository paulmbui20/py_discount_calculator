def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.

    Args:
        price (float): Original price of the item
        discount_percent (float): Discount percentage to apply

    Returns:
        float: Final price after discount if discount is 20% or higher,
               otherwise original price
    """
    if 20 <= discount_percent <= 100:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

def main():
    """
    Main function to interact with the user and calculate discounts.
    """
    print("=== Discount Calculator ===")
    print("Enter the item details to calculate the final price.")
    print("Discount will only be applied if it's between 20% and 100%.\n")

    try:
        # Get user input for a price
        while True:
            try:
                original_price = float(input("Enter the original price of the item: KES: "))
                if original_price < 0:
                    print("Error: Price cannot be negative. Please try again.")
                    continue
                if original_price == 0:
                    print("Error: Price cannot be zero. Please try again.")
                    continue
                break
            except ValueError:
                print("Error: Please enter a valid number for the price.")

        # Get user input for discount percentage
        while True:
            try:
                discount_percent = float(input("Enter the discount percentage (0-100): "))

                if discount_percent < 0:
                    print("Error: Discount percentage cannot be negative. Please try again.")
                    continue

                if discount_percent > 100:
                    print("Error: Discount percentage cannot exceed 100%. Please try again.")
                    continue

                if discount_percent > 80:
                    # Warn user for unusually high discounts
                    confirm = input(f"Warning: {discount_percent}% is a very high discount. Are you sure? (yes/no): ").lower()
                    if confirm not in ['yes', 'y']:
                        print("Please enter the discount percentage again.")
                        continue

                break
            except ValueError:
                print("Error: Please enter a valid number for the discount percentage.")

        # Calculate final price
        final_price = calculate_discount(original_price, discount_percent)

        # Display results
        print("\n" + "="*50)
        print("CALCULATION RESULTS:")
        print("="*50)
        print(f"Original Price: KES: {original_price:,.2f}")
        print(f"Discount Percentage: {discount_percent}%")

        if 20 <= discount_percent <= 100:
            discount_amount = original_price * (discount_percent / 100)
            amount_saved = discount_amount
            print(f"Discount Amount: KES: {discount_amount:,.2f}")
            print(f"Amount Saved: KES: {amount_saved:,.2f}")
            print(f"Final Price after {discount_percent}% discount: KES: {final_price:,.2f}")

            # Additional info for high discounts
            if discount_percent >= 50:
                savings_percentage = (amount_saved / original_price) * 100
                print(f"Great deal! You're saving {savings_percentage:.1f}% off the original price!")

        elif discount_percent > 100:
            print("Invalid discount: Cannot exceed 100%")
            print(f"Final Price: KES: {final_price:,.2f}")
        else:
            print("No discount applied (discount must be 20% or higher)")
            print(f"Final Price: KES: {final_price:,.2f}")

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    main()
# Function to calculate final price after applying discount
def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    - price: original price of the item (float or int)
    - discount_percent: discount percentage (float or int)

    Returns the final price after applying discount if discount >= 20,
    otherwise returns the original price.
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price


# Main program
if __name__ == "__main__":
    try:
        # Get input from the user
        price = float(input("Enter the original price of the item: "))
        discount_percent = float(input("Enter the discount percentage: "))

        # Calculate final price
        final_price = calculate_discount(price, discount_percent)

        # Print result
        if discount_percent >= 20:
            print(f"Discount applied! Final price: ${final_price:.2f}")
        else:
            print(f"No discount applied. Price remains: ${final_price:.2f}")

    except ValueError:
        print("❌ Please enter valid numbers for price and discount percentage.")

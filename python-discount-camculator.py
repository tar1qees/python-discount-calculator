def calculate_discount(cost, percent):
    """Return the final price after applying discount rules."""
    if percent >= 20:
        # calculate discount amount
        reduced = cost * (percent / 100)
        return cost - reduced
    # if discount too small, ignore
    return cost


# Ask user for details
original = float(input("Enter item price: "))
offer = float(input("Enter discount percentage: "))

# Get final price using function
new_price = calculate_discount(original, offer)

# Output result
if offer >= 20:
    print(f"🎉 Discount applied! Your item now costs: {new_price:.2f}")
else:
    print(f"⚠️ Discount too small, no change. Final price: {new_price:.2f}")

from decimal import Decimal

bill_amount = Decimal(input("Bill amount: "))
tip_rate = Decimal("0.25")
tip = (bill_amount * tip_rate).quantize(Decimal("0.01"))
total = bill_amount + tip

# The f prefix inserts the values inside braces. Without it, the braces print as text.
# The :.2f format displays each amount with two decimal places.
print(f"Tip: {tip:.2f}")
print(f"Total: {total:.2f}")

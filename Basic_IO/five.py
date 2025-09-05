purchase = float(input("Enter purchase amount: ₹"))


if purchase > 5000:
    discount = purchase * 0.20
else:
    discount = purchase * 0.10

final_amount = purchase - discount

# Print bill
print("\n===== Online Store Bill =====")
print(f"Purchase Amount : ₹{purchase:.2f}")
print(f"Discount        : ₹{discount:.2f}")
print(f"Final Amount    : ₹{final_amount:.2f}")
print("=============================")
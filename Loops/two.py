# Banking System with 5% Interest

balance = float(input("Enter initial balance: "))

print("\nMonth-wise Balance with 5% Interest:")
for month in range(1, 13):
    balance += balance * 0.05
    print(f"Month {month}: ₹{balance:.2f}")

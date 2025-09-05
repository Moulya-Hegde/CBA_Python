def compound_interest(principal, rate, time):
    # Formula: A = P * (1 + r/100)^t
    amount = principal * (1 + rate/100) ** time
    ci = amount - principal
    return ci

principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the rate of interest: "))
time = float(input("Enter the time period in years: "))

ci = compound_interest(principal, rate, time)
print(f"The compound interest is: {ci:.2f}")

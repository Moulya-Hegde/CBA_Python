time = int(input("Enter show time (24-hour format): "))
price = float(input("Enter ticket price: "))

if time < 17:
    discount = price * 0.30
    final_price = price - discount
    print(f"Matinee Show 🎬 | Ticket Price after 30% discount: ₹{final_price:.2f}")
else:
    print(f"Evening Show 🎥 | Ticket Price: ₹{price:.2f}")
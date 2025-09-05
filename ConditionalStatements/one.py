age = int(input("Enter passenger age: "))

if age < 5:
    print("Ticket: Free")
elif age <= 60:
    print("Ticket: Full Ticket")
else:
    print("Ticket: Half Ticket")
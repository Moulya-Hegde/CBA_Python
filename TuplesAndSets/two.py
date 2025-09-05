people = [("John", 17), ("Alice", 20), ("Bob", 25), ("Eve", 15)]

adults = [person for person in people if person[1] > 18]

print("Adults:", adults)

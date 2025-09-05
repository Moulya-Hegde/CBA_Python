vehicles = set()

def register_vehicle(number):
    if number in vehicles:
        print(f"❌ Vehicle {number} is already registered.")
    else:
        vehicles.add(number)
        print(f"✅ Vehicle {number} registered successfully.")

register_vehicle("KA01AB1234")
register_vehicle("KA01AB1234")
register_vehicle("KA05XY5678")

print("All registered vehicles:", vehicles)

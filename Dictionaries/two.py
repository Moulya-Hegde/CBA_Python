products = {
    "pen": 10,
    "notebook": 50,
    "eraser": 5,
    "bag": 500
}

product = input("Enter product name: ").lower()

if product in products:
    print(f"The price of {product} is {products[product]}")
else:
    print("Product not found.")

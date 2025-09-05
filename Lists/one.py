items=["Brocoli","Potato","Tomato","Onion","Carrot","Apple","Banana","Orange","Mango","Watermelon"]
search=input("Enter the item to search: ")
if search.capitalize() in items:
    print("Item found")
else:
    print("Item not found")
    
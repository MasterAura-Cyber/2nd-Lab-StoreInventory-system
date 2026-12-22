items = []

def add_item():
    name = input("Enter item name: ")
    price = float(input("Enter item price: "))
    quantity = int(input("Enter quantity: "))

    item = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    items.append(item)

    print(f"{name} added successfully!")

while True:
    choice = input("1-Add  0-Exit: ")

    if choice == "1":
        add_item()
    elif choice == "0":
        break

print("\nItems:", items)
# ===== INVENTORY MANAGEMENT SYSTEM =====

inventory = {}
transactions = []

# Load inventory from file
def load_inventory():
    try:
        file = open("inventory.txt", "r")
        for line in file:
            pid, name, category, price, qty, reorder = line.strip().split(",")
            inventory[pid] = {
                "name": name,
                "category": category,
                "price": float(price),
                "qty": int(qty),
                "reorder": int(reorder)
            }
        file.close()
    except FileNotFoundError:
        pass

# Save inventory to file
def save_inventory():
    file = open("inventory.txt", "w")

    for pid, product in inventory.items():
        file.write(
            f"{pid},{product['name']},{product['category']},"
            f"{product['price']},{product['qty']},{product['reorder']}\n"
        )

    file.close()

# Add product
def add_product():
    pid = input("Enter Product ID: ")

    if pid in inventory:
        print("Product ID already exists!")
        return

    name = input("Enter Product Name: ")
    category = input("Enter Category: ")
    price = float(input("Enter Unit Price: "))
    qty = int(input("Enter Quantity: "))
    reorder = int(input("Enter Reorder Level: "))

    inventory[pid] = {
        "name": name,
        "category": category,
        "price": price,
        "qty": qty,
        "reorder": reorder
    }

    print("Product Added Successfully!")

# Log transaction
def log_transaction(pid, action, qty):
    transactions.append(f"{action} - {pid} - Qty:{qty}")

# Stock In
def stock_in():
    pid = input("Enter Product ID: ")

    if pid in inventory:
        qty = int(input("Enter Quantity to Add: "))
        inventory[pid]["qty"] += qty
        log_transaction(pid, "IN", qty)
        print("Stock Updated!")
    else:
        print("Product Not Found!")

# Stock Out
def stock_out():
    pid = input("Enter Product ID: ")

    if pid in inventory:
        qty = int(input("Enter Quantity to Remove: "))

        if qty <= inventory[pid]["qty"]:
            inventory[pid]["qty"] -= qty
            log_transaction(pid, "OUT", qty)
            print("Stock Removed!")
        else:
            print("Insufficient Stock!")
    else:
        print("Product Not Found!")

# View inventory
def view_inventory():
    print("\n===== INVENTORY =====")

    for pid, product in inventory.items():
        value = product["price"] * product["qty"]

        print(pid,
              product["name"],
              product["category"],
              product["price"],
              product["qty"],
              "Value =", value)

# Low stock alert
def low_stock_alert():
    print("\n===== LOW STOCK ALERT =====")

    for pid, product in inventory.items():

        if product["qty"] <= product["reorder"]:
            print(pid, "-", product["name"])

# Total value
def get_total_value():
    total = 0

    for product in inventory.values():
        total += product["price"] * product["qty"]

    return total

# Generate report
def generate_report():

    categories = set()

    highest_product = ""
    highest_value = 0

    for pid, product in inventory.items():

        categories.add(product["category"])

        value = product["price"] * product["qty"]

        if value > highest_value:
            highest_value = value
            highest_product = product["name"]

    low_count = 0

    for product in inventory.values():
        if product["qty"] <= product["reorder"]:
            low_count += 1

    print("\n======= INVENTORY REPORT =======")
    print("Total Products   :", len(inventory))
    print("Total Stock Value:", get_total_value())
    print("Categories       :", ", ".join(categories))
    print("Low Stock Items  :", low_count)
    print("Highest Value Item:", highest_product)

# Main Program
load_inventory()

while True:

    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1.Add Product")
    print("2.Stock In")
    print("3.Stock Out")
    print("4.View Inventory")
    print("5.Low Stock Alert")
    print("6.Report")
    print("7.Save & Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_product()

    elif choice == 2:
        stock_in()

    elif choice == 3:
        stock_out()

    elif choice == 4:
        view_inventory()

    elif choice == 5:
        low_stock_alert()

    elif choice == 6:
        generate_report()

    elif choice == 7:
        save_inventory()
        print("Inventory Saved Successfully!")
        break

    else:
        print("Invalid Choice!")
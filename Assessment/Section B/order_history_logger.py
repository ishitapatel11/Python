
# Order History File Logger

import json

def load_orders():
    try:
        with open("orders.json", "r") as file:
            orders = json.load(file)

    except FileNotFoundError:
        orders = []

    return orders

def save_orders(orders):
    with open("orders.json", "w") as file:
        json.dump(orders, file, indent=4)

def add_order():
    orders = load_orders()

    customer_name = input("Enter customer name: ").strip()

    if customer_name == "":
        print("Customer name cannot be empty.")
        return

    items_input = input("Enter food items separated by commas: ")
    items = [item.strip() for item in items_input.split(",") if item.strip()]

    if len(items) == 0:
        print("Please enter at least one food item.")
        return

    try:
        total_amount = float(input("Enter total amount (Rs.): "))

        if total_amount < 0:
            print("Amount cannot be negative.")
            return

    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    order_status = input("Enter order status: ").strip()

    if order_status == "":
        print("Order status cannot be empty.")
        return

    # Creating order dictionary
    new_order = {
        "customer_name": customer_name,
        "items": items,
        "total_amount": total_amount,
        "order_status": order_status
    }


    orders.append(new_order)


    save_orders(orders)

    print("\nOrder saved successfully!")


def view_orders():
    orders = load_orders()

    if len(orders) == 0:
        print("No previous orders found.")
        return

    print("\n========== ORDER HISTORY ==========")

    for number, order in enumerate(orders, start=1):
        print("\nOrder Number:", number)
        print("Customer:", order["customer_name"])
        print("Items:", ", ".join(order["items"]))
        print("Total Amount: Rs.", order["total_amount"])
        print("Status:", order["order_status"])

    print("\n===================================")



while True:
    print("\n===== ORDER HISTORY SYSTEM =====")
    print("1. Add New Order")
    print("2. View Orders")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_order()

    elif choice == "2":
        view_orders()

    elif choice == "0":
        print("Exiting Order History System.")
        break

    else:
        print("Invalid choice. Please try again.")

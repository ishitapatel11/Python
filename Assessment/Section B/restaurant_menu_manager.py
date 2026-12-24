# Restaurant Menu Manager
menu = {
    "Paneer Tikka": {"price": 220, "category": "Starter"},
    "Veg Manchurian": {"price": 180, "category": "Starter"},
    "Paneer Butter Masala": {"price": 250, "category": "Main Course"},
    "Veg Biryani": {"price": 200, "category": "Main Course"},
    "Gulab Jamun": {"price": 80, "category": "Dessert"},
    "Ice Cream": {"price": 100, "category": "Dessert"}
}

def view_menu():
    print("\n--------- RESTAURANT MENU ---------")
    print(f"{'No.':<5}{'Dish Name':<25}{'Price':<12}{'Category'}")
    print("-----------------------------------")

    for number, (dish, details) in enumerate(menu.items(), start=1):
        print(f"{number:<5}{dish:<25}Rs. {details['price']:<8}{details['category']}")


def filter_category():
    category = input("Enter category (Starter/Main Course/Dessert): ").strip().lower()

    print("\nItems in", category.title(), ":")

    found = False

    for dish, details in menu.items():
        if details["category"].lower() == category:
            print(dish, "- Rs.", details["price"])
            found = True

    if not found:
        print("No items found in this category.")

def search_dish():
    dish_name = input("Enter dish name: ").strip().lower()

    found = False

    for dish, details in menu.items():
        if dish.lower() == dish_name:                                   
            print("\nDish:", dish)
            print("Price: Rs.", details["price"])
            print("Category:", details["category"])
            found = True
            break

    if not found:
        print("Dish not found.")

while True:
    print("\n===== RESTAURANT MENU MANAGER =====")
    print("1. View All Menu Items")
    print("2. Filter by Category")
    print("3. Search for a Dish")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        view_menu()

    elif choice == "2":
        filter_category()

    elif choice == "3":
        search_dish()

    elif choice == "0":
        print("Thank you for visiting!")
        break

    else:
        print("Invalid choice. Please try again.")

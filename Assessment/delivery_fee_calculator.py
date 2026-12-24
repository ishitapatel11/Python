# Delivery Fee Calculator

order_value = float(input("Enter order value (Rs.): "))
distance_km = float(input("Enter delivery distance (km): "))

if order_value < 0 or distance_km < 0:
    print("Error: Order value and distance cannot be negative.")

else:
    if order_value >= 500:
        delivery_fee = 0
    elif distance_km <= 5:
        delivery_fee = 30
    else:
        delivery_fee = 60

    final_amount = order_value + delivery_fee

    print("\n------ FOOD DELIVERY BILL ------")
    print("Item Total: Rs.", round(order_value, 2))
    print("Delivery Fee: Rs.", delivery_fee)
    print("Final Amount: Rs.", round(final_amount, 2))
    print("--------------------------------")

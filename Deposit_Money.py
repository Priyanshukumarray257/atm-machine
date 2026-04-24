def deposit_money(user):
    amount = float(input("Enter amount to deposit: "))

    user["balance"] += amount
    user["transactions"].append(f"Deposited ₹{amount}")

    print("Money Deposited Successfully")
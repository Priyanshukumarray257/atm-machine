def withdraw_money(user):
    amount = float(input("Enter amount to withdraw: "))

    if amount <= user["balance"]:
        user["balance"] -= amount
        user["transactions"].append(f"Withdraw ₹{amount}")
        print("Please collect your cash")
    else:
        print("Insufficient Balance")
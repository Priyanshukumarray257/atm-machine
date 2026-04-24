def show_statement(user):
    print("\n--- Transaction Statement ---")

    if len(user["transactions"]) == 0:
        print("No Transactions Yet")
    else:
        for t in user["transactions"]:
            print(t)
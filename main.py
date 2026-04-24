from Display_Balance import display_balance
from Deposit_Money import deposit_money
from Withraw_money import withdraw_money
from statement import show_statement


user = {
    "balance": 10000,
    "transactions": []
}

while True:

    print("\n===== ATM MENU =====")
    print("1. Display Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Statement")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        display_balance(user)

    elif choice == "2":
        deposit_money(user)

    elif choice == "3":
        withdraw_money(user)

    elif choice == "4":
        show_statement(user)

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid Choice")
"""Menu program for the Cellphone Load Wallet."""

from load_wallet import LoadWallet


def ask_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Please enter a valid number.")


def create_wallet():
    print("=== Create Your Load Wallet ===")
    while True:
        try:
            name = input("Owner name: ").strip()
            if not name:
                raise ValueError("Name is required.")
            number = input("Mobile number (09XXXXXXXXX): ").strip()
            balance = ask_amount("Starting balance: ")
            if not 0 <= balance < float("inf"):
                raise ValueError("Starting balance must be zero or more.")
            return LoadWallet(name, number, balance)
        except ValueError as error:
            print(f"Error: {error}\n")


def main():
    wallet = create_wallet()
    print("Wallet created successfully!")

    while True:
        print("\n=== Cellphone Load Wallet ===")
        print("1. Top up load")
        print("2. Send load (same network)")
        print(f"3. Send to other network (PHP {LoadWallet.SERVICE_FEE} fee)")
        print("4. Check balance")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        try:
            if choice == "1":
                amount = ask_amount("Top up amount: ")
                wallet.top_up(amount)
                print(f"Top up successful. New balance: PHP {wallet.balance:.2f}")
            elif choice in ("2", "3"):
                number = input("Recipient number: ").strip()
                amount = ask_amount("Amount to send: ")
                if choice == "2":
                    wallet.send_load(number, amount)
                else:
                    wallet.send_with_fee(number, amount)
                    print(f"Service fee: PHP {LoadWallet.SERVICE_FEE:.2f}")
                print(f"Sent PHP {amount:.2f} to {number}.")
                print(f"Remaining balance: PHP {wallet.balance:.2f}")
            elif choice == "4":
                wallet.show_balance()
            elif choice == "5":
                print("Thank you for using Load Wallet!")
                break
            else:
                print("Invalid choice. Enter 1 to 5.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()

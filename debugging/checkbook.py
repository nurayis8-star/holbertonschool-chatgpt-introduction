#!/usr/bin/python3


class Checkbook:
    """Represents a simple checkbook supporting deposits, withdrawals, and balance checks."""

    def __init__(self):
        """Initialize the checkbook balance to 0.0."""
        self.balance = 0.0

    def deposit(self, amount):
        """Add a positive amount to the balance and print the updated balance."""
        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        print("Current Balance: ${:.2f}".format(self.balance))

    def withdraw(self, amount):
        """Withdraw a positive amount if sufficient funds exist; otherwise print an error."""
        if amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            print("Current Balance: ${:.2f}".format(self.balance))

    def get_balance(self):
        """Print the current account balance."""
        print("Current Balance: ${:.2f}".format(self.balance))


def get_valid_amount(prompt):
    """Prompt the user until a valid positive numeric amount is entered."""
    while True:
        try:
            amount = float(input(prompt))
            if amount <= 0:
                print("Please enter a positive number.")
                continue
            return amount
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def main():
    """Run the interactive checkbook loop with input error handling."""
    cb = Checkbook()
    while True:
        action = input("What would you like to do? (deposit, withdraw, balance, exit): ").strip().lower()
        if action == 'exit':
            break
        elif action == 'deposit':
            amount = get_valid_amount("Enter the amount to deposit: $")
            cb.deposit(amount)
        elif action == 'withdraw':
            amount = get_valid_amount("Enter the amount to withdraw: $")
            cb.withdraw(amount)
        elif action == 'balance':
            cb.get_balance()
        else:
            print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()

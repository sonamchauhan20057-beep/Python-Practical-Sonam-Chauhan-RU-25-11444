# Name: Sonam Chauhan
# Roll Number: RU-25-11444
# Unit: 3
# Question: 3.1
# Program: Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, holder_name, opening_balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # protected attribute
        self.holder_name = holder_name
        self.__balance = float(opening_balance)  # private balance
        self.transaction_history = [f"Account opened with {opening_balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append(f"Deposited {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Transaction declined: insufficient balance (overdraft protection).")
        else:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrawn {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if other is self:
            print("Cannot transfer to the same account.")
        elif amount <= 0 or amount > self.__balance:
            print("Invalid transfer amount or insufficient balance.")
        else:
            self.__balance -= amount
            other.__balance += amount
            self.transaction_history.append(f"Transferred {amount:.2f} to {other._account_number}")
            other.transaction_history.append(f"Received {amount:.2f} from {self._account_number}")
            print("Transfer successful.")

    def get_balance(self):
        return self.__balance

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def display(self):
        print(f"Account: {self._account_number} | Holder: {self.holder_name}")
        print(f"Balance: Rs. {self.__balance:.2f}")
        print("Transactions:", self.transaction_history)

accounts = {}

def main():
    while True:
        print("\n===== BANK MENU =====")
        print("1. Create account  2. Deposit  3. Withdraw")
        print("4. Transfer  5. Check balance  6. Update interest rate")
        print("7. Display transactions  8. Exit")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                number = input("Enter 6-12 digit account number: ").strip()
                name = input("Enter account holder name: ")
                balance = float(input("Enter opening balance: "))
                if number in accounts:
                    print("Account already exists.")
                else:
                    accounts[number] = BankAccount(number, name, balance)
                    print("Account created successfully.")

            elif choice in {"2", "3", "5", "7"}:
                number = input("Enter account number: ").strip()
                account = accounts.get(number)
                if account is None:
                    print("Account not found.")
                    continue
                if choice == "2":
                    account.deposit(float(input("Amount to deposit: ")))
                elif choice == "3":
                    account.withdraw(float(input("Amount to withdraw: ")))
                elif choice == "5":
                    print("Available balance: Rs.", account.get_balance())
                else:
                    account.display()

            elif choice == "4":
                sender_no = input("Sender account number: ").strip()
                receiver_no = input("Receiver account number: ").strip()
                if sender_no not in accounts or receiver_no not in accounts:
                    print("Both accounts must exist.")
                    continue
                amount = float(input("Transfer amount: "))
                accounts[sender_no].transfer(accounts[receiver_no], amount)

            elif choice == "6":
                rate = float(input("Enter annual interest rate (e.g. 0.05 for 5%): "))
                BankAccount.update_interest_rate(rate)
                print("Interest rate updated.")

            elif choice == "8":
                print("Thank you for using the banking application.")
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Input error:", error)

if __name__ == "__main__":
    main()

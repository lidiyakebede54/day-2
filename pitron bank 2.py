class Account:
    def __init__(self, owner, account_number,balance ):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self,value):
        self.__balance = value

    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("no negatives")
        self.__balance += amount
    def withdraw(self,amount):
        if amount <= 0:
            raise ValueError("must be positive")
        if amount > self.__balance:
            raise ValueError("overdraft")
        self.__balance -= amount
    def statement(self):
        return (
        f"Account: {self.owner} | "
        f"Balance: {self.balance}"
    )
account1 = Account("Tsega","CBE0001",5000)
account1.deposit(2000)
account1.withdraw(3500)
account1.balance
print(account1.balance)
print(f"{account1.owner} with account number {account1.account_number} has {account1.balance} remaining.")

account2 = Account("yonas","CBE0001",4700)
account2.deposit(3000)
account2.withdraw(2800)
account2.balance
print(account2.balance)
print(f"{account2.owner} with account number {account2.account_number} has {account2.balance} remainig.")
class SavingAccount(Account):
    def __init__(self,owner,account_number,balance,interest_rate):
        super().__init__(owner,account_number, balance)
        self.interest_rate = interest_rate
    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.deposit(interest)
    def statement(self):
        return (
            f"SavingAccount: {self.owner} | "
            f"Balance: {self.balance} | Rate: {self.interest_rate}"
        )

class CurrentAccount(Account):
    def __init__(self,owner,account_number,balance,overdraft):
        super().__init__(owner, account_number, balance)
        self.overdraft = overdraft
    def withdraw(self, amount):
        if amount <= self.balance + self.overdraft:
         self.balance = self.balance - amount
        else:
             raise ValueError("withdrawal exceeds balance and overdraft.")
    def statement(self):
        return (
        f"CurrentAccount: {self.owner} | "
        f"Balance: {self.balance} | Overdraft: {self.overdraft}"
    )
 
accounts = [
    Account("Tsega", "CBE0001", 5000),
    SavingAccount("Yonas", "CBE0002", 4700, 0.05),
    CurrentAccount("Abebe", "CBE0003", 3000, 2000)
]


for account in accounts:
    print(account.statement())
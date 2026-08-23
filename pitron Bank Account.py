class Account:
    def __init__(self, owner, account_number,balance ):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance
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
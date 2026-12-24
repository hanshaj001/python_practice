class Account:
    def __init__(self,acc_num,balance):
        self.acc_num = acc_num
        self.balance = balance
    def deposit(self,amt):
        self.balance+=amt
    def withdraw(self,amt):
        self.balance-=amt
    def display_balance(self):
        print("Your amount :",self.balance)

class SavingAccount(Account):
    def __init__(self, acc_num, balance,min_balance):
        super().__init__(acc_num, balance)
        self.min_balance = min_balance
    def withdraw(self, amt):
        self.balance-=amt
        print("withdraw amt",amt," Ramaning: ",self.balance)
        

class CurrentAccount(Account):
    def __init__(self, acc_num, balance,overdraft_limit):
        super().__init__(acc_num, balance)
        self.overdraft_limit = overdraft_limit



s1 = SavingAccount("1234",5000,1000)
abc = s1.withdraw(200)


class BankAccount:
    bank_name = "Our Good Bank"

    def __init__(self,acc_num,balance):
        self.acc_num = acc_num
        self.balance = balance

    def show_Self(self):
        print(f"Account num :{self.acc_num}, balance {self.balance}")

    classmethod
    def from_string (cls,text):
        acc_num, balance = text.split(",")
        return cls(acc_num,float(balance))
    
    staticmethod
    def is_valid_amt(amt):
        return amt > 0

acc = BankAccount.from_string("A-110,2500")
acc.show()
print(BankAccount.is_valid_amt(5000,"hansh"))
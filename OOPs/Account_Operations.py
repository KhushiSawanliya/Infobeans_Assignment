class BankAccount:
    def _init_(self,acc_no,holder_name,balance):
        self.acc_no=acc_no
        self.holder_name=holder_name
        self.balance=balance
    def deposite(self,amount):
        self.balance=self.balance+amount
    def withdrawal(self,amount):
        self.balance=self.balance-amount
    def display(self):
        print("Account Number : ",self.acc_no)
        print("Account Holder Name : ",self.holder_name)
        print("Final Balance : ",self.balance)
    
acc_no=int(input("Enter Account Number : "))
holder_name=input("Enter Account Holder Name : ")
balance=float(input("Opening Balance : "))
a1=BankAccount(acc_no,holder_name,balance)

deposite=float(input("Deposite : "))
a1.deposite(deposite)

withdrawal=float(input("Withdrawal : "))
a1.withdrawal(withdrawal)
a1.display()
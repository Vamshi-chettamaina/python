class Bank:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account_no=acc
    def debit(self,amount):
        self.balance -=amount
        print('rs ',amount,'was debited')
        print('total balance is :', self.get_bal())
    def credit(self,amount):
        self.balance +=amount
        print('rs',amount,'was credited')
        print('total balance is :',self.get_bal())
    def get_bal(self):
        return self.balance
print('enter the account details :')

# obj=Bank(30000,12345)

bal=int(input('enter the balance:'))
acc=int(input('enter the account number:'))
obj=Bank(bal,acc)
if obj.account_no==12345:

   value=int(input('enter the amount to debit:'))
   obj.debit(value)
   value1=int(input('enter the amount to credit:'))
   obj.credit(value1)
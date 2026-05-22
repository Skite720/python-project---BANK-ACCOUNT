from account import Account                        # import the Account class from account.py file
class CheckingAccount(Account):

    def __init__(self, accountId=0, balance=0, annualInterest=0):                     # constructor of class
        Account.__init__(self, accountId, balance, annualInterest)                    # calls base class constructor

    def withdraw(self, amount):                                           # withdraw function checks if balance is less than 0 or not
        if (float(Account.balance) - float(amount)) < 0:                  # if balance goes below 0 it levy monthly service charge of 20
            Account.monthlyServiceCharges = 20
            Account.balance = float(Account.balance) - float(amount)
            print("Withdraw not possible")
        else:
            Account.withdraw(self, amount)

    def monthlyProc(self):                                              # monthlyProc function calculates the monthly service charges
        Account.monthlyServiceCharges = int(Account.numberWithdrawals) * 5
        Account.monthlyProc(self)

    def __str__(self):                                                  # string function to print the object of the class
        return "Account Id : %d   Balance : %f  " % (int(self.accountID), float(self.balance))

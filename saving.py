from account import Account                                    # import the Account class from account.py

class SavingAccount(Account):
    status = ''

    def __init__(self, accountId=0, balance=0, annualInterest=0):             # constructor of the SavingAccount
        Account.__init__(self, accountId, balance, annualInterest)           # calls the base class constructor
        if float(Account.balance) < 30:
            self.status = False
        else:
            self.status = True

    def deposit(self, amount):                                     # deposit function. it sets the account status to active or inactive
        if self.status == False:
            if (float(Account.balance) + float(amount)) < 30:
                Account.deposit(self, amount)
                self.status = False
            else:
                Account.deposit(self, amount)
                self.status = True
        else:
            Account.deposit(self, amount)

    def withdraw(self, amount):                            # withdraw function checks the account status and allows withdraw for active account only
        if self.status == False:
            print("withdraw not possible. Your account is inactive due to less balance")
        else:
            Account.withdraw(self, amount)

    def monthlyProc(self):              # monthlyProc calculates the monthly service charges if applicable and calls the monthlyProc function of base class
        if int(Account.numberWithdrawals) > 4:
            Account.monthlyServiceCharges = (int(Account.numberWithdrawals) - 4) * 2

        else:
            Account.monthlyServiceCharges = 0

        Account.monthlyProc(self)
        if float(Account.balance) < 30:
            self.status = False

    def __str__(self):                          # __str__ function to print the object of saving account object

        return "Account Id : %d   Balance : %f  Account Status : %s " % (
        int(self.accountID), float(self.balance), (self.status))


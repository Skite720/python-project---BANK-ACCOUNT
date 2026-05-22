# -*- coding: utf-8 -*-
"""
Created on Tue Feb 27 12:31:48 2018

@author:
"""

class Account :
    
    accountID = 0
    balance = 0.00
    
    numberDeposit = 0
    numberWithdrawals = 0
    annualInterest = 0.00
    monthlyServiceCharges = 0
    
    begbalance = 0.00
    endbalance = 0.00
    totaldeposit = 0.00
    totalwithdraw = 0.00
    totalsrvchrg = 0.00
  
    def __init__(self,accountId=0, balance=0, annualInterest=0):          # constructor to initialize the object
        self.accountID = accountId
        self.balance = balance
        self.annualInterest = annualInterest
        self.numberDeposit = 0
        self.numberWithdrawals = 0
        self.monthlyServiceCharges = 0.00
        Account.begbalance = balance
        
    def deposit(self, amount):                                             # deposit function adds the amount to balance
        self.balance = float(self.balance) + float(amount)                 # and increment the numberDeposit by 1
        self.numberDeposit += 1
        Account.totaldeposit += float(amount)
        
    def withdraw(self, amount):                                     # withdraw function subtracts the amount from balance
        self.balance = float(self.balance) - float(amount)          # and increment the numberWithdrawals by 1
        self.numberWithdrawals += 1
        Account.totalwithdraw += float(amount)
    def calcInterest(self):                                             #  calcInterest function calculates the monthly interest
        monthlyInterestRate = float(self.annualInterest) / 12
        monthlyInterest = float(self.balance) * float(monthlyInterestRate)
        self.balance = float(self.balance) + float(monthlyInterest)
        
    def monthlyProc(self):                                          # monthlyProc subtracts the monthly service charges from balance
                                                                    # and calculates the interest and resets count variables to 0
        Account.totalsrvchrg += float(self.monthlyServiceCharges)
        self.balance = float(self.balance) - float(self.monthlyServiceCharges)
        self.calcInterest()
        Account.endbalance = self.balance
        self.numberDeposit = 0
        self.numberWithdrawals = 0
        self.monthlyServiceCharges = 0
    
    def __str__(self):                                              # prints the object of the class as string value
        return "Account Id : %d   Balance : %f  " % (int(self.accountID),float(self.balance))
    
    


        
        
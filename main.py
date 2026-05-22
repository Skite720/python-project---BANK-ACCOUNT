from account import Account                                     # import statements to import all the classes
from saving import SavingAccount
from checking import CheckingAccount

def main():

    # get the input for account id, balance and annual interest from user

    acID = input("Enter Account Id : ")
    bal = input("Enter bank balance : ")
    intrst = input("Enter Annual Interest rate : ")

    while True:

        actype = input(" Enter 1 for saving account, 2 for checking account, 0 to exit : ")       # select type of account 1 for saving 2 for checking

        if actype == "1":
            savacc = SavingAccount(acID, bal, intrst)           # creates the object of saving account
            ch = 0
            while int(ch) < 5:
                print("1. Deposit")
                print("2. Withdraw")
                print("3. Monthly Process")
                print("4. Display Account")
                print("5. Exit")
                ch = input("Enter your choice : ")
                if int(ch) == 1:
                    amount = input("Enter amount to deposit : ")
                    savacc.deposit(amount)                     # call the deposit function


                elif int(ch) == 2:
                    amount = input("Enter amount to withdraw : ")
                    savacc.withdraw(amount)                    # call the withdraw function

                elif int(ch) == 3:
                    savacc.monthlyProc()                       # call the monthly proc function

                elif int(ch) == 4:
                    print(savacc)                              # call the __str__ function of the saving account object
                    print ("Beginning Balance : %f" % (float(Account.begbalance)))
                    print ("Total Deposits : %f" % (float(Account.totaldeposit)))
                    print ("Total Withdrawals : %f" % (float(Account.totalwithdraw)))
                    print ("Total Service Charges : %f" % (float(Account.totalsrvchrg)))
                    print ("End Balance : %f" % (float(Account.endbalance)))
                else:
                    break

        elif actype == "2":
            chkacc = CheckingAccount(acID, bal, intrst)            # create the object of checking account
            ch = 0
            while int(ch) < 5:
                print("1. Deposit")
                print("2. Withdraw")
                print("3. Monthly Process")
                print("4. Display Account")
                print("5. Exit")
                ch = input("Enter your choice : ")
                if int(ch) == 1:
                    amount = input("Enter amount to deposit : ")
                    chkacc.deposit(amount)                             # call the deposit function of account class
                elif int(ch) == 2:
                    amount = input("Enter amount to withdraw : ")
                    chkacc.withdraw(amount)                            # call the withdraw function of checking account
                elif int(ch) == 3:
                    chkacc.monthlyProc()                               # call the monthly proc function of checking account
                elif int(ch) == 4:
                    print(chkacc)                                      # call the __str__ function of checking account
                    print ("Beginning Balance : %f" % (float(Account.begbalance)))
                    print ("Total Deposits : %f" % (float(Account.totaldeposit)))
                    print ("Total Withdrawals : %f" % (float(Account.totalwithdraw)))
                    print ("Total Service Charges : %f" % (float(Account.totalsrvchrg)))
                    print ("End Balance : %f" % (float(Account.endbalance)))

                else:
                    break
        elif actype == "0":
            break;

        else:
            print("Wrong Account Type. Please enter 1 or 2 only ")
            continue

main()               # call the main() function

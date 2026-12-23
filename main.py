from bankaccount import BankAccount

while True:
    print("___MENU___" , "\n" ,
          "1.Create account" , "\n" ,
          "2.Deposit" , '\n' ,
          "3.Withdraw" , '\n' ,
          "4.Show history" , ' \n' ,
          "5.Number of transactions" , "\n" ,
          "6.Close account" , "\n" ,
          "0.Exit")
    inp = int(input("Enter Menu:"))
    if inp == 1:
        try:
            owner = str(input("please enter the name of owner of account:"))
            balance = float(input("please enter balance of account:"))
            account = BankAccount(owner , balance)
            print(account)
        except ValueError as e:
            print(e)
    elif inp == 2:
        try:
            value = float(input("Enter the deposit amount:"))
            print(account.deposit(value))
        except ValueError as e:
            print(e)
    elif inp == 3:
        try:
            value = float(input("Enter the withdraw amount:"))
            print(account.withdraw(value))
        except ValueError as e:
            print(e)
    elif inp == 4:
        print(account.history)
    elif inp == 5:
        print(len(account))
    elif inp == 6:
        print(account.close_account())
    elif inp == 0:
        print("GOODBYE!")
        break
        
    
    
#Changing inventory to a negative value
acc_1 = BankAccount("Ali", 5000)
#acc_1.balance = -500

#Testing comparison operators
acc_2 = BankAccount("Reza", 3000)
#Equality
print(acc_1 == acc_2)
#Superiority
print(acc_1 > acc_2)
#add 
acc_3 = acc_1 + acc_2
print(acc_3)
#transformation to float
print(float(acc_1))
#Review of the account's logical status
if acc_1:
    print("Account is active")
else:
    print("Account is close")
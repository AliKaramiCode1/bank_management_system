from copy import deepcopy

class BankAccount():
    def __init__(self , owner , balance):
        self.owner = owner
        self.is_active = True
        self.balance = balance
        self.__history = []
 
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self , value):
        if self.is_active == False:
            raise ValueError("The account is closed")
        if value >= 0:
            self.__balance = value
        else:
            raise ValueError("Balance cannot be negative")
            
    def deposit(self , value):
        if self.is_active == False:
            raise ValueError("The account is closed")
        
        if value > 0:
            self.__balance += value
            self.__history.append({"deposit" : value})
            return f"The deposit was made.New balance:{self.__balance}"
        else:
            raise ValueError("The deposited amount cannot be 0 or negative")
    
    def withdraw(self , value):
        if self.is_active == False:
            raise ValueError("The account is closed")
            
        if value > 0:
            self.__balance -= value
            self.__history.append({"withdraw" : value})
            return f"The withdraw was made.New balance:{self.__balance}"
        else:
            raise ValueError("The withdrawal amount cannot be 0 or negative")
            
    @property 
    def history(self):
        return deepcopy(self.__history)
    
    def __len__(self):
        return len(self.__history)
    def __getitem__(self , index):
        return self.__history[index]
    def __str__(self):
        return f"Owner : {self.owner} | Balance : {self.__balance}"
    def __repr__(self):
        return f"BankAccount(owner={self.owner} , balance={self.__balance})"
    def __eq__(self , other):
        return self.__balance == other.__balance
    def __lt__(self , other):
        return self.__balance < other.__balance
    def __gt__(self , other):
        return self.__balance > other.__balance
    def __add__(self , other):
        return BankAccount(owner = f"{self.owner} & {other.owner}" , balance = self.__balance + other.__balance)
    def __iadd__(self , value):
        self.deposit(value)
        return self
    def __float__(self):
        return float(self.__balance)
    def __bool__(self):
        if self.is_active == False or self.__balance == 0:
            return False
        else:
            return True
    
    def close_account(self):
        self.is_active = False
        return "The account deactivated"    
    
    

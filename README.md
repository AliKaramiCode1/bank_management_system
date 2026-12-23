# Bank Account Management System

Project Level: Easy
Project Type: University Project

---

## Project Description

Professor's Assignment (Original Problem Statement):

### Project: Developing a Bank Account Management System in Multiple Phases

Submission Deadline: 1405/10/02 (Persian Calendar)

Submission Requirements

- Submit the project source code on GitHub.
- Record a video explaining the code and submit it via Telegram.
- Students must have a thorough understanding of every part of the code and be able to explain the implementation logic of each section.

---

# Phase 1: Basic Structure and Data Security

## 1. Define the Class

Define a class named "BankAccount".

## 2. Constructor ("__init__")

The constructor must accept two parameters:

- "owner": The account holder's name. This attribute must be stored as a public attribute.
- "balance": The initial account balance.

## 3. Manage the Balance Using "@property"

The account balance ("balance") must never have a negative value.

- Implement a getter using the "@property" decorator to return the internal balance.
- Implement a setter using the "@balance.setter" decorator.
- If the input value ("value") is less than zero, raise a "ValueError" with the message ""Balance cannot be negative."".
- Otherwise, store the input value in the internal variable.

## 4. Implement Transaction Methods

### A. "deposit(amount)"

Define a method for depositing money with the following conditions:

- If the deposit amount is zero or negative, raise a "ValueError".
- Otherwise, add the amount to the account balance.

### B. "withdraw(amount)"

Define a method for withdrawing money with the following conditions:

- The requested amount must be positive.
- The account must have sufficient funds.
- If the balance is insufficient, raise a "ValueError" with the message ""Insufficient funds."".
- If all conditions are met, subtract the requested amount from the account balance.

---

# Phase 2: Transaction History and List-Like Behavior

In this phase, extend the "BankAccount" class to record and manage the account's transaction history.

## 1. Create a Transaction History List

In the "__init__" constructor, create an empty list named "history" to store transaction records.

## 2. Record Transactions

Extend the "deposit" and "withdraw" methods so that, after each successful operation, its details are added to the "history" list as a string.

Examples:

- ""Deposit: 2000""
- ""Withdraw: 1000""

Note: Failed transactions must not be added to the history.

## 3. Create a Read-Only "history" Property

Define a property named "history" using the "@property" decorator.

It must return the transaction history.

Security Note: To prevent users outside the class from directly modifying the history list, return a copy of the list.

## 4. Implement Magic Methods

### A. "__len__"

Override this method so that calling "len(account)" returns the total number of transactions recorded in the bank account.

### B. "__getitem__"

Override this method to allow access to transactions by index.

Examples:

- "account[0]" returns the first recorded transaction.
- "account[1]" returns the second recorded transaction.

Goal: These methods should make it possible to interact with the account's transaction history in a list-like manner.

---

# Phase 3: Operator Overloading

In this phase, extend the "BankAccount" class so that various operations can be performed on bank accounts using Python operators.

## 1. Display Account Information

Override the magic methods "__str__" and "__repr__".

### A. "__str__"

This method must return the bank account's information as a human-readable string.

Output Format:

"Account [Name] | Balance: [Amount] Toman"

### B. "__repr__"

This method must return a string in a Python-style representation showing how the object can be constructed.

Example:

"BankAccount('Ali', 5000)"

## 2. Compare Bank Accounts

Override the following magic methods:

- "__eq__": Check whether two bank accounts are equal.
- "__lt__": Check whether one account's balance is less than another account's balance.

Note: Both methods must compare bank accounts based o

n their balances, not the account holders' names.

## 3. Implement Arithmetic Operations

### A. "__add__"

Override this method to allow two bank accounts to be added using the "+" operator.

When the following expression is evaluated:

"acc1 + acc2"

A new object of the "BankAccount" class must be created with:

- An account holder name formed by combining the names of the two account holders (for example, ""Ali & Reza"").
- A balance equal to the sum of the balances of the two accounts.

### B. "__iadd__"

Override this method to support the "+=" operator for increasing an account's balance.

For example, when the following statement is executed:

"account += 1000"

The amount of 1,000 Toman must be deposited into the account, exactly as if "deposit(1000)" had been called.

Note: In this case, "__iadd__" must use the logic and validation implemented in the "deposit" method.

---

# Phase 4: Type Conversion and Advanced Account State

In this phase, extend the "BankAccount" class so that it supports account activation/deactivation, type conversion, and Boolean evaluation.

## 1. Add an Account Status Attribute

Add a new attribute named "is_active" to the "__init__" constructor.

- This attribute must default to "True".
- "True" indicates that the account is active.
- "False" indicates that the account is inactive.

## 2. Close the Account

Define a method named "close_account()" that changes the account's status to inactive when called.

In other words, set "is_active" to "False".

## 3. Restrict Balance Changes for Inactive Accounts

Extend the balance setter ("@balance.setter") by adding a new condition:

- If the account is inactive ("is_active == False"), any attempt to change its balance, including depositing money, must be prevented.
- In this situation, raise a "ValueError" with the message ""Account is blocked."".
- This check must be performed before applying any change to the balance.

## 4. Convert the Balance to a Float ("__float__")

Define the magic method "__float__" so that executing:

"float(account)"

returns the account balance as a floating-point ("float") number.

## 5. Evaluate the Account's Boolean State ("__bool__")

Define the magic method "__bool__" to evaluate the account according to these conditions:

- If the account is inactive, return "False".
- If the account balance is zero, return "False".
- Otherwise, return "True".

Goal: This method makes it possible to use a bank account object directly in conditional statements.

Example:

if account:
    ...

In this case, the condition is evaluated based on whether the account is active and has a non-zero balance.

---

Required Test Scenarios

Write a function named "main()" and use it to test all the features implemented in the "BankAccount" class.

You may use "try...except" blocks to handle possible errors.

### 1. Create an Account and Display Its Information

Create a bank account with the following details and display its information using "print()":

account = BankAccount("Ali", 5000)

### 2. Test Transactions and Transaction History

- Make a deposit.
- Make a withdrawal.
- Print the transaction history.
- Display the number of recorded transactions using "len()".

### 3. Test Balance Validation

Attempt to set the account balance to a negative value:

account.balance = -500

Check whether a "ValueError" with an appropriate message is raised.

### 4. Create a Second Account

Create another bank account with the following details:

acc2 = BankAccount("Reza", 3000)

### 5. Test Comparison Operators

Use the following statements to test the comparison methods.

Check whether the two accounts are equal:

print(account == acc2)

Check whether the first account's balance is greater than the second account's balance:

print(account > acc2)

### 6. Test the Addition Operator

Add two bank accounts using the "+" operator and display the resulting account:

acc3 = account + acc2
print(acc3)

### 7. Test Closing an Account

- Close the account using the "close_account()" method.
- 
- After the account has been deactivated, attempt to deposit money into it.
- Verify that a "ValueError" with the message "
- "Account is blocked."" is raised.

### 8. Test Type Conversion and Boolean Evaluation

#### A. Convert the Balance to a Float

Convert the account balance to a "float" and print it:

print(float(account))

#### B. Check the Account's Boolean State

Use the following conditional statement to check the account's status:

if account:
    ...

- If the account is active and has a balance, print an appropriate message.
- Otherwise, display a message indicating that the account is inactive or has no balance.

---

Wishing you success, progress, and many days filled with learning and great achievements!









# Bank Account Management System

A simple **console-based Bank Account Management System developed in Python** to practice Object-Oriented Programming (OOP), exception handling, conditional statements, user input validation, and menu-driven programming.

This project simulates basic banking operations such as checking the account balance, depositing money, and withdrawing money. PIN authentication is required before performing account-related operations.

---

## Project Overview

The **Bank Account Management System** is a beginner-friendly Python project that demonstrates how classes and objects can be used to represent a bank account.

The program provides a menu-driven interface where the user can:

- Check their account balance
- Deposit money
- Withdraw money
- Exit the application

For security, the user must enter the correct account PIN before checking the balance or performing any transaction.

The project also demonstrates how Python exception handling can be used to handle invalid inputs and prevent the program from terminating unexpectedly.

---

## Objectives

The main objectives of this project are to practice:

- Python Classes and Objects
- Constructors using `__init__()`
- Instance attributes
- Instance methods
- Conditional statements
- `while` loops
- Menu-driven programming
- `try-except` exception handling
- Multiple exception types
- `raise` keyword
- Input validation
- Boolean return values
- Basic banking transaction logic

---

## Features

### PIN Authentication

The program asks the user to enter their PIN before allowing access to account operations.

The program handles:

- Correct PIN
- Incorrect PIN
- Non-numeric PIN input

Example:

```text
Enter your account pin : 1111
ERROR : Please provide correct pin...
```

---

### Check Balance

The user can check the current account balance after successful PIN verification.

Example:

```text
Enter your account pin : 1234
Your current bank balance is 98000
```

---

### Deposit Money

Users can deposit money into their account.

The program validates that the deposit amount is greater than zero.

Example:

```text
Enter amount to deposit : 5000
Enter your account pin : 1234
5000.0 has been deposited.
After deposit balance is : 103000.0
```

---

### Withdraw Money

Users can withdraw money after successful PIN authentication.

The program checks:

1. Whether the amount is greater than zero.
2. Whether sufficient balance is available.

Example:

```text
Enter amount to withdraw : 2000
Enter your account pin : 1234
2000.0 withdrawn successfully
Your current bank balance is : 101000.0
```

If the withdrawal amount is greater than the available balance:

```text
ERROR : Insufficient balance. Your current balance is 1000
```

---

### Exception Handling

The project uses exception handling to prevent invalid inputs from crashing the program.

Handled situations include:

- Non-numeric PIN
- Incorrect PIN
- Invalid deposit amount
- Invalid withdrawal amount
- Insufficient balance
- Invalid numerical input

---

## Concepts Used

### 1. Object-Oriented Programming

A `Bank` class is created to represent a bank account.

```python
class Bank:
```

The class contains account information and methods for performing banking operations.

---

### 2. Constructor

The `__init__()` constructor initializes the account details.

```python
def __init__(self, name, balance, original_pin):
    self.name = name
    self.balance = balance
    self.original_pin = original_pin
```

The following attributes are maintained:

| Attribute      | Description             |
|----------------|-------------------------|
| `name`         | Account holder name     |
| `balance`      | Current account balance |
| `original_pin` | Account PIN             |

---

### 3. Methods

The `Bank` class contains the following methods:

| Method        | Purpose                                |
|---------------|----------------------------------------|
| `check_pin()` | Verifies the account PIN               |
| `deposit()`   | Deposits money into the account        |
| `withdraw()`  | Withdraws money from the account       |
| `display()`   | Displays the current balance           |

---

### 4. Exception Handling

The project uses:

```python
try
except
```

to handle errors safely.

For example:

```python
try:
    amount = float(input("Enter amount to deposit : "))
except ValueError:
    print("ERROR : Amount should contain numbers only..")
```

---

### 5. Raising Exceptions

The `raise` keyword is used to manually generate exceptions when invalid conditions occur.

For example:

```python
if amount <= 0:
    raise ValueError(
        "Deposit amount should be positive (more than 0).."
    )
```

---

## Program Flow

```text
Start
  |
  v
Create Bank Account
  |
  v
Display Bank Menu
  │
  ├── 1. Check Balance
  │        |
  |        v
  │   Verify PIN
  │       │
  │       ├── Correct -> Display Balance
  │       └── Incorrect -> Display Error
  │
  ├── 2. Deposit
  │       │
  │       v
  │   Verify PIN
  │       │
  │       v
  │   Validate Amount
  │       │
  │       v
  │   Update Balance
  │
  ├── 3. Withdraw
  │       │
  │       v
  │   Verify PIN
  │       │
  │       v
  │   Validate Amount
  │       │
  │       v
  │   Check Available Balance
  │       │
  │       v
  │   Update Balance
  │
  └── 4. Exit
          │
          v
         End
```

---

## Sample Output

### Check Balance

```text
------------------------------
        BANK MENU
------------------------------

1. Check Balance
2. Deposit
3. Withdraw
4. Exit

Enter your choice : 1

Enter your account pin : 1234
Your current bank balance is 98000
```

### Deposit

```text
Enter your choice : 2
Enter amount to deposit : 5000
Enter your account pin : 1234

5000.0 has been deposited.
After deposit balance is : 103000.0
```

### Withdrawal

```text
Enter your choice : 3
Enter amount to withdraw : 2000
Enter your account pin : 1234

2000.0 withdrawn successfully
Your current bank balance is : 101000.0
```

### Invalid PIN

```text
Enter your choice : 1
Enter your account pin : 5555

ERROR : Please provide correct pin...
```

### Invalid Amount

```text
Enter amount to deposit : -500

ERROR : Deposit amount should be positive (more than 0)..
```

---

## Technologies Used

- **Python 3**
- Object-Oriented Programming
- Exception Handling
- Console / Command-Line Interface

No external libraries are required.

---

## Project Structure

```text
bank-account-management-python/
│
├── bank_account.py
├── README.md
└── .gitignore
```

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Prajnavi/bank-account-management.git
```

### 2. Navigate to the project directory

```bash
cd bank-account-management
```

### 3. Run the Python program

```bash
python bank_account.py
```

Depending on your system, you may need:

```bash
python3 bank_account.py
```

---

## Demo Account

The project uses dummy account information for demonstration purposes.

| Detail          | Value     |
|-----------------|-----------|
| Account Holder  | Demo User |
| Initial Balance | 98000     |
| Demo PIN        | 1234      |

> **Note:** The PIN and account information are hard-coded demo values and should not be used for a real banking application.

---

## Limitations

This is a beginner-level console project.

Current limitations include:

- No database
- No user registration
- PIN is hard-coded
- No transaction history
- No account number generation
- No encryption or secure authentication
- Data is lost when the program terminates
- No graphical user interface

---

## Possible Future Improvements

- [ ] Add multiple bank accounts
- [ ] Add account number generation
- [ ] Add transaction history
- [ ] Add money transfer between accounts
- [ ] Add change PIN functionality
- [ ] Add account creation and login
- [ ] Add database integration using MySQL/OracleSQL
- [ ] Add file-based data persistence
- [ ] Improve authentication and security
- [ ] Add transaction logging

---


## Author

Name: *Prajnavi*
Email : *prajnavimuniyal@gmail.com*

---

##  License

This project is created as a part of **learning Pythom**.
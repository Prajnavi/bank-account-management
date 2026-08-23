''' Bank Account Management '''
'_____________________________'

class Bank:
    def __init__(self, name, balance, original_pin):
        self.name=name
        self.balance=balance
        self.original_pin=original_pin

    def check_pin(self):
        try:
            pin=int(input("Enter your account pin : "))
            if pin!=self.original_pin:
                raise Exception("Please provide correct pin...")
            return True
        except ValueError:
            print("ERROR : Pin should contain numbers only..")
            return False
        except Exception as e:
            print("ERROR : ", e)
            return False
        

    def deposit(self, amount):
        if self.check_pin():
            try : 
                if amount<=0:
                    raise ValueError("Deposit amount should be positive (more than 0)..")
                self.balance+=amount
                print(f"{amount} has been deposited.")
                print(f"After deposit balance is : {self.balance}")
            except ValueError as e:
                print("ERROR : ", e)
            except TypeError:
                print("ERROR : Please enter the amount in number format...")

    def withdraw(self, amount):
        if self.check_pin():
            try: 
                if amount<=0:
                    raise ValueError("Withdraw amount should be greater than ZERO...")
                if amount>self.balance:
                    raise ValueError(f"Insufficient balance. Your current balance is {self.balance}")
                self.balance-=amount
                print(f"{amount} withdrawn successfully")
                print(f"Your current bank balance is : {self.balance}")
            except ValueError as e:
                print("ERROR : ", e)
            except TypeError:
                print("ERROR : Please enter the amount in number format...")

    def display(self):
        if self.check_pin():
            print(f"Your current bank balance is  {self.balance}")

# creating object
user=Bank("Demo User",98000, 1234)
print()

# menu driven program
while(True):
    print()
    print('-'*30)
    print("\tBANK MENU")
    print('-'*30)
    print()
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice=input("Enter your choice : ")    
    if choice=='1':
        user.display()
    elif choice=='2':
        try:
            amount=float(input("Enter amount to deposit : "))
        except ValueError:
            print("ERROR : Amount should contain numbers only..")
        else:
            user.deposit(amount)
    elif choice=='3':
        try:
            amount=float(input("Enter amount to withdraw : "))
        except ValueError:
            print("ERROR : Amount should contain numbers only..")
        else:
            user.withdraw(amount)
    elif choice=='4':
        print("Thank You for using Bank....")
        break
    else:
        print("Invalid choice! Please try again....")
import random

class khanbank:
    def __init__(self, name, account_no, balance, address, atm_pin):
        self.name = name
        self.account_no = account_no
        self.balance = balance
        self.address = address
        self.atm_pin = atm_pin
        
        
        

    def disp(self):
        print(f"name : {self.name}")
        print(f"account no : {self.account_no}")
        print(f"address : {self.address}")
        print(f"balance : {self.balance}")

    def atm(self):
        entered_pin = int(input("Enter your pin"))
        if(self.atm_pin == entered_pin):
            while True:
                print("\n" + "="*30)
                print("Khan bank ATM Menu")
                print("="*30)
                print("1. Withdraw")
                print("2. Deposit")
                print("3. Check Balance")
                print("4. Exit")
                self.swipe = input("Swipe your card")
                if(self.swipe == "1"):
                    self.mywithdrawalamount = int(input("Enter the amount you want to withdraw"))
                    if(self.balance > self.mywithdrawalamount):
                        print(f"amount withdrawed = {self.mywithdrawalamount}")
                        self.balance = self.balance - self.mywithdrawalamount
                    else:
                        print("Transanction failed : You must maintain a minimum balance of rupees 1")
                
                elif(self.swipe == "2"):
                    self.mydepositamount = int(input("Enter the amount you want to deposit"))
                    print(f"amount deposited = {self.mydepositamount}")
                    self.balance = self.balance + self.mydepositamount
                
                elif(self.swipe == "3"):
                    print(f"your balance is {self.balance}")
                    
                elif(self.swipe == "4"):
                    print("Thankyou for using our bank")
                    break
        else:
            print("Your pin is wrong")

        return self.balance
            



    
myname = input("Enter your full name ")
myaccountno = random.randint(1, 100000000)
mybalance = int(input("Enter your balance "))
myaddress = input("Enter your address ")
mypin = int(input("Enter your atm pin: "))

bank_info = khanbank(myname, myaccountno, mybalance, myaddress, mypin)
#bank_info.disp()
bank_info.atm()
print(bank_info.balance)
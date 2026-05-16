import time
import os

class Create:
    def __init__(self, accno, name, gender, phone,__pin):
        self.accno = accno
        self.name = name
        self.gender = gender
        self.phone = phone
        self.__pin = __pin
        self.bal = 20000
    
    def deposit(self,amount):
        self.bal += amount
        print("Amount desposited Successfully")
        time.sleep(2)
        print("Do you want to check your balance???(yes/no): ")
        a = input()
        if a=="yes":
            print("Enter your Account password: ")
            b = int(input())
            if b == self.__pin:
                print(f"Balance Amount: {self.bal}")
                time.sleep(1)
                print("Screen will be cleared in 5-SECONDS.............")
                time.sleep(5)
                os.system("cls")
            else:
                print("Invalid Password")
        else:
            print("Thank you !!!")
            
    
    def withdraw(self,amount):
        if self.bal<amount:
            print("Invalid Bank balance!!!")
            time.sleep(2)
            print("Do you want to check your balance???(yes/no): ")
            a = input()
            if a=="yes":
                print("Enter your Account password: ")
                b = int(input())
                if b == self.__pin:
                    print(f"Balance Amount: {self.bal}")
                    time.sleep(1)
                    print("Screen will be cleared in 5-SECONDS.............")
                    time.sleep(5)
                    os.system("cls")
                else:
                    print("Invalid Password")
            else:
                print("Thank you !!!")  
        else:
            print("Enter your Account password: ")
            b = int(input())
            if b == self.__pin:
                self.bal -=  amount
                print("Amount withdrawn Succesfully")
                time.sleep(2)
                print("Do you want to check your balance???(yes/no): ")
                a = input()
                if a=="yes":
                    print("Enter your Account password: ")
                    b = int(input())
                    if b == self.__pin:
                        print(f"Balance Amount: {self.bal}")
                        time.sleep(1)
                        print("Screen will be cleared in 5-SECONDS.............")
                        time.sleep(5)
                        os.system("cls")
                    else:
                        print("Invalid Password")
                elif a == "no":
                    print("Thank you!!!")
                else:
                    print("You entered Wrong option")

    def show_bal(self):
        print("Enter your Account password: ")
        b = int(input())
        if b == self.__pin:
            print(f"Balance Amount: {self.bal}")
            time.sleep(1)
            print("Screen will be cleared in 10-SECONDS.............")
            time.sleep(10)
            os.system("cls")
            
        else:
            print("Invalid Password")

    def show(self):
        print(self.__pin)
        print("Enter your Account password: ")
        b = int(input())
        if b == self.__pin:
            print(f"Account Holder Name: {self.name}")
            print(f"Account Number: {self.accno}")
            print(f"Gender: {self.gender}")
            print(f"Phone Number: {self.phone}")
            print(f"Account Balance: {self.bal}")
            time.sleep(1)
            print("Screen will be cleared in 10-SECONDS.............")
            time.sleep(10)
            os.system("cls")
            
        else:
            print("Invalid Password")

    def transfer1(self,amount):
        if self.bal<amount:
            print("Invalid Bank balance !!!")
        else:
            print("Enter your Account password to transfer Money: ")
            b = int(input())
            if b == self.__pin:
                self.bal -= amount
            else:
                    print("Invalid Password")

    def transfer2(self,amount):
        self.bal += amount
        print("Amount transfered Succesfully")
        
        print("Do you want to check your balance???(yes/no): ")
        a = input()
        if a=="yes":
            time.sleep(2)
            print(f"Balance Amount: {self.bal}")
            time.sleep(1)
            print("Screen will be cleared in 5-SECONDS.............")
            time.sleep(5)
            os.system("cls")
            
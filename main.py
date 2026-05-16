from create_account import *
import random
accounts={}
while True:
    print(" 1.Create Account\n 2.Deposit Amount\n 3.Withdraw Amount\n 4.Transfer Amount\n 5.Check Bank Balance\n 6. View Details\n 7.Automatic Account Creator")
    a = int(input("Enter your Choice(1-6): "))

    if a == 1:
        print(".............Enter Account details to Create your account............")
        time.sleep(1)
        name=input("Enter Account Holder Name: ")
        gender=input("Enter Gender: ").upper()
        phone=int(input("Enter phone number: "))
        pass1=int(input("Enter account pin: "))
        pass2=int(input("Confirm your Account pin: "))
        if pass1 == pass2:
            accno = random.randint(100,999)
            holder = Create(accno,name,gender,phone,pass2)
            accounts[accno]=holder
            print("Generating Your Account number.........")
            time.sleep(2)
            print("Please! Wait a moment ............")
            time.sleep(3)
            print(f"Account Number for {name}-> {accno}")
            time.sleep(1)   
            print("Account Created Successfully\n")

        else:
            print("Password is Not Matching!!! Please try again")
    elif a == 2:
        a = int(input("Enter your Account number: "))
        if a in accounts:
            b=int(input("Enter the Amount to deposit"))
            accounts[a].deposit(b)
        else:
            print("Account does not exist........Create your account First....")
    elif a == 3:
        a=int(input("Enter your Account number: "))
        if a in accounts:
            b=int(input("Enter the Amount to Withdraw: "))
            accounts[a].withdraw(b)
        else:
            print("Account does not exist........Create your account First....")
    elif a == 4:
        a = int(input("Enter your Account number: "))
        if a in accounts:
            a1 = int(input("Enter the Amount to transfer: "))
            b = int(input("Enter the Account number to which you want to transfer the money: "))
            if b in accounts:
                accounts[a].transfer1(a1)
                accounts[b].transfer2(a1)
            else:
                print(f"Account number {b} does not Exist !!! ")
        else:
            print(f"Account number {a} does not Exist !!! ")
    elif a == 5:
        a = int(input("Enter your Account number to check your Bank balance: "))
        if a in accounts:
            accounts[a].show_bal()

    elif a == 6:
        a = int(input("Enter your Account number to see details: "))
        if a in accounts:
            accounts[a].show()
        else:
            print("Account doesnot exist!!!")

    elif a == 7:
        holder = Create(123,"Naveen","MAle",9363986182,3123)
        accounts[123]=holder
        holder = Create(121,"Dheva","FeMAle",9363775726,3123)
        accounts[121]=holder
        print("Please! Wait a moment ............")
        time.sleep(1)   
        print("Account Created Successfully\n")
        print(accounts)
    else:
        print("You Entered Wrong option, Please try again !!!")
        exit(0)

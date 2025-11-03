#Module 1: Assignment - RBAC and Authentication Mini-App- Lana Hendrickson

#varables
from username import dictnary, dictnary2
userLevel = 0
quitCheck = 0
userLogin = ""

#function
def loginStart():
    print("Welcome to Login")
    userLevel = int(input("To login as a Admin type 1. To login as a User type 2: "))
    global status
    if userLevel == 1:
        status = 1
    elif userLevel == 2:
        status = 2
    else:
        print("Input was not a vaild user type")
        

def login():
    tryCount = 1
    if status == 1:
        while tryCount <= 3:
            userLogin = input("Please type in your username: ")
            if userLogin in dictnary.values():
                print("Welcome Admin")
                break
            else:
                print("That username is not apart of the admin level database please try again")
                tryCount += 1
    elif status == 2:
        while tryCount <= 3:
            userLogin = input("Please type in your username: ")
            if userLogin in dictnary2.values():
                print("Welcome User")
                break
            else:
                print("That username is not apart of the user level database please try again")
                tryCount += 1
    else:
        print("You ran out of atempts.")
            


#ouput
loginStart()
login()

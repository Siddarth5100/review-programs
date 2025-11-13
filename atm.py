# atm management

def login_authentication():
    user_pin_no = 4321
    pin_no_attempt = 3

    pin_no = input("enter the 4 digit pin number: ")
    
    while pin_no_attempt > 3:
        if int(pin_no) != user_pin_no:
            return "wrong pin, try again"
        else:
            return "pin no verified"


print(login_authentication())
# diamond pattern

def diamond_pattern():

    user_input = input("Enter the number here :")

    if user_input.strip() == "":
        print("empty values not allowed")
        return
    
    if not user_input.isdigit():
        print("Enter number")
        return

        
    converted_input = int(user_input)
    print("-------------",converted_input)

    if converted_input <= 0:
        print("enter positive odd numbers")
        return

    if converted_input % 2 == 0:
        print("invlaid, enter odd number")
        return
    
    


    

diamond_pattern()
'''
5.Intermediate: Factorial Calculation 
Write a program that takes a non-negative integer n as input
and uses a while loop to calculate and print its factorial.
Handle n=0 as 1.
'''

def factorial_calculation():

    number = int(input("Enter the number here :"))
    # print("Number entered:", number) # for debug

    if number < 0:
        print("Enter non-negative number")
        return

    if number == 0:
        print(1)
        return
    
    current_number = number
    # print("current number :", current_number) # for debug
    factorial_result = 1   
    # print("factorial result :", factorial_result) # for debug

    while current_number > 1:
        factorial_result = factorial_result * current_number
        # print("current factorial:",factorial_result) # for debug
        current_number -= 1
        # print("next number to multiply:", current_number) # for debug

    print("The factorial is:", factorial_result)

    
factorial_calculation()
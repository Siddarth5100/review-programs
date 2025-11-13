'''
6.  Intermediate: Sum of Digits 
Write a program that takes an integer as input 
and uses a while loop with modulo and division to calculate 
and print the sum of its digits.
'''

def sum_of_digits():

    user_input = input("Enter the number :")
    # print("number entered :", type(user_input), user_input) # debug

    if not user_input.isdigit():
        print("Please enter digits only")
        return
    
    number = int(user_input)

    if number < 0:
        print("Enter the positive number")
        return

    sum_of_digits = 0

    while number > 0:
        last_digit = number % 10
        sum_of_digits = sum_of_digits + last_digit
        number = number // 10

    print("Sum of digit is:", sum_of_digits)

sum_of_digits()

# eg for reference
# num = 123
# print(num % 10)
# print(num // 10)
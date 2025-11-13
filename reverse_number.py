'''
7. Intermediate: Reverse a Number 
Write a program that takes an integer as input 
and uses a while loop to reverse its digits
and print the reversed number.
'''

# def reverse_number():

#     number = input("Enter the number :")
#     print(number)
#     print(type(number))

#     reversed_number = number[::-1]
#     print(reversed_number)

#     reverse_no = int(reversed_number)
#     print(type(reverse_no))

# reverse_number()

def reverse_number():

    number = int(input("Enter the number: "))
    print(number, type(number))

    if number <= 0:
        print("print grater than 0")
        return

    reversed_number = 0

    while number > 0:
        last_digit = number % 10
        reversed_number = reversed_number * 10 + last_digit
        number = number // 10

    print("Reversed number is:", reversed_number)

reverse_number()
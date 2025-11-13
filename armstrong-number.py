'''
9. Intermediate: Armstrong Number Write a program that takes an integer n as input,
counts its digits with a loop, then uses another loop to check
if it's an Armstrong number (sum of digits raised to power of digit count equals n). 
Print “Armstrong” or “Not Armstrong”.
'''

def armstrong_number():

    number = input("Enter the number : ")  # user input

    no_len = len(number)        # count of digitd    

    count = 0

    for num in number:        
        count += int(num) ** no_len
        print(count)    

    if int(number) == count:
        print("It is armstrong")
    else:
        print("no")

armstrong_number()






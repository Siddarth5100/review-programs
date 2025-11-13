# q1:
# Take one input from the user
# print the value & its datatype
# 123 "123" 12.5 True

'''
user_input = input("enter the input :")

print(user_input, type(user_input))
'''

# Why did it show <class 'str'>
# ans: input() always return string, no matter what we type
# until we mention a particular datatype

"--------------------------------------------------------------------"

# q2:
# Takes two inputs from user
# print sum of both the inputs & data type of the result
# try without coverting input 1st & try after converting to integers

'''
user_input_1 = input("enter the input :")
user_input_2 = input("enter the input :")

total = user_input_1 + user_input_2
print(total, type(total))

user_1 = int(input("enter the input :"))
user_2 = int(input("enter the input :"))

total = user_1 + user_2
print(total, type(total))
'''

# after both tries, explian what difference you observe?
# ans: without converting it is string so that is not adding as the number,
# it just add along with it using + 11 + 12 = 1112
# with converting, we mentioned int data type in input 
# so python will get as string and as it is mentioned 
# it as we want int it will get converted to number 
# and + will act as arithmetic operators so number 11 + 12 = 23

# q3:
# Ask the user for age. If age is greater than or equal to 18
# print "Eligible to vote". Else → print "Not eligible".
# try both without converting, with converting

'''
age = input("enter your age")

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")

age = int(input("enter your age"))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")
'''

# Q4:
# take two inputs 1. entered_pin(from user) stored_pin(predefined, eg 4321)
#  compare them & print if correct "pin verified" if not "wrong"
#  without conversion 1st & with conversion

'''
# without converting datatype
stored_pin = 4321
print("stored:", type(stored_pin))

entered_pin = input("enter the pin :")
print("entered:", type(entered_pin))

if entered_pin == stored_pin:
    print("Pin verified")
else:
    print("Wrong pin")

# with converting datatype
stored_pin = 4321

entered_pin = int(input("enter the pin :"))

if entered_pin == stored_pin:
    print("Pin verified")
else:
    print("Wrong pin")
'''    

# why one version fails even when you type the same number?
# ans:
# == Equality check return false if not same type(data) >=, <=, >, < ordering comparison
# python doesn't know how to order a str & int
# == allowed between any types - retrun True or False
# >=, <= etc allowed only between comparable types(same type)

# q5

'''
number = input("Enter number :")

print(number == 10)
print(number >= 10)

number = int(input("Enter number :"))

print(number == 10)
print(number >= 10)
'''

# explicit & implicit ?
# explicit = type conversion manually
# implicit = automatic 

'''
num_1 = int(input("Enter number here :"))
num_2 = int(input("Enter number here :"))

sum_of = num_1 + num_2

print(sum_of, type(sum_of))

num_1 = int(input("enter here :"))
num_2 = float(input("enter here :"))

total = num_1 + num_2
print(total, type(total))
'''

# Q6
# take 3 inputs 1 str 2 int 3 float
# convert and perform there operations one by one convert total str to int
# add the result to float, print final sum and type

'''
input_1 = str(input("Enter here :"))
input_2 = int(input("Enter here :"))
input_3 = float(input("Enter here :"))

str_num = int(input_1) + input_2
print(str_num, type(str_num))

total = str_num + input_3
print(total, type(total))
'''

# Que
'''
user_input = input("enter the input:")

print(user_input, type(user_input))
# convert_input = int(user_input)
# print(convert_input, type(convert_input))

if user_input.isdigit():
    convert_input = int(user_input)
elif user_input.count('.') == 1 and user_input.replace('.','').isdigit():
    number = float(user_input)  
else:
    print("Invalid number entered")

'''
# try except
'''
user_input = input("Enter here:")

try:
    converted_to = float(user_input)
    print("converted to :", converted_to, type(converted_to))
except:
    print("Invalid number entered")
'''

# functions - practice
'''
def add_numbers():
    a = int(input("enter the number here: "))
    b = int(input("enter the number here: "))
    print(a, type(a), b, type(b))

    if (type(a) != int and float) and (type(b) != int and float):
        print("Enter valid input")

    else:
        total = a + b
        print(total, type(total))
        return total

add_numbers()

'''

def num_user():
    
    attempts = 0
    
    while attempts < 3:
        a =input("enter the number here :")
        
        if a.isdigit() or (a.count('.') == 1 and a.replace('.','').isdigit()):
            return float(a)
        
        else:
            print("Invalid try again!")
            attempts += 1
    print("Max attempts reached")

num_user()
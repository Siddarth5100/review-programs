# name = input("Enter your name: ")

# while name == "":
#     print("Name is not there!")
#     name = input("Enter your name: ")


# print(f"Hi {name}")

# age = int(input("Enter the age :"))

# while age < 0:
#     print("Age can't be negative or empty!")
#     age = int(input("Enter the age :"))

# print(f"Your age is {age} years old")

# food = input("Enter a food you like (q to quit): ")

# while not food == "q":
#     print(f"You like {food}")
#     food = input("Enter another food you like (q to quit): ")

# print("bye")

# num = int(input("Enter a number between 1 -10:"))

# while num < 1 or num > 10:
#     print(f"{num} is not valid")
#     num = int(input("Enter a # between 1 - 10: "))

# print(f"Your number is {num}")


# i = 0
# while(i==0):
#     print(i)
#     i = 1;

# for i in range(1,6):
#     print(i)

# i = 1
# while(i<6):
#     print(i)
#     i=i+1

# i = 10

# while(i<=200):
#     print(i, end=",")
#     i=i+10


# i = 10

# while(i > 0):
#     print(i)
#     i=i-1

# n = 5
# spaces = n // 2

# print(" " + spaces + "*")


def max_numb():

    num_1 = input()
    num_2 = input()
    num_3 = input()

    if num_1 > num_2:
        if num_1 > num_3:
            print(num_1)
        else:
            print(num_3)
    else:
        if num_2 > num_3:
            print(num_2)
        else:
            print(num_3)

max_numb()
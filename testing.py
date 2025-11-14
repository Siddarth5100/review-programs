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


# def max_numb():

#     num_1 = input()
#     num_2 = input()
#     num_3 = input()

#     if num_1 > num_2:
#         if num_1 > num_3:
#             print(num_1)
#         else:
#             print(num_3)
#     else:
#         if num_2 > num_3:
#             print(num_2)
#         else:
#             print(num_3)

# max_numb()



# list = [1,2,3,4,5]

# print(list[0], list[-1])


# groceries = [["apple", "orange", "banana", "coconut"], 
#             ["celery", "carrots", "potatoes"], 
#             ["chicken", "fish", "turkey"]]


# for collection in groceries:
#     for food in collection:
#         print(food, end=" ")
#     print()

# dial_numbers = [[1,2,3],
#                 [4,5,6],
#                 [7,8,9],
#                 ["*",0,"#"]]

# for nums in dial_numbers:
#     for no in nums:
#         print(no, end=" ")

#     print()


# list_num = [[1,2,3],
#             [3,4,5],
#             [6,7,8]]

# # print(list_num[1][1])

# # print(list_num[0])
# # print(list_num[1])
# # print(list_num[2])

# for list in  list_num:
#     # print(list)
#     for n in list:
#         print(n, end=" ")
#     print()





mat_1 = [[1,2],
         [3,4]]

mat_2 = [[5,6],
        [7,8]]




m_1 = [[1],
       [2]]

m_2 = [[3],
       [4]]

m1 = [1]
m2 = [2]

# if m1 and m2:
#     print(m1[0] + m2[0])
# else:
#     print(False)



# a = [2,4,6,5]
# b = [1,3,5,3]


# result = [0,0,0,0]

# for i in range(len(a)):
#     if len(a) == len(b):
#         result[i] = a[i] + b[i]
#     else:
#         print("Not equal")
#         break 

# print(result)


'''
row_length_1 = len(matrix_1)
print("Row length", row_length_1)

col_length_1 = len(matrix_1[0])
print("Column length", col_length_1)

if row_length_1 == col_length_1:
    print("It's equal")
else:
    print("No")

row_length_2 = len(matrix_2)
print("Row length", row_length_2)

col_length_2 = len(matrix_2[0])
print("Column length", col_length_2)

if row_length_2 == col_length_2:
    print("It's equal")
else:
    print("No")

if row_length_1 == row_length_2:
    print("Both row: It is equal")
else:
    print("Both row: Not equal")

if col_length_1 == col_length_2:
    print("col : It is equal")
else:
    print("col : Not equal")

'''

# alpha = [["a","b"],
#          ["d","e","f"],
#          ["h","i","j","k"]]

# print(len(alpha))

# for char in alpha:
#     print(len(char))
#     print(char[1])



# print(alpha)
# print(alpha[2])
# print(len(alpha))
# print(len(alpha[1]))
# print(alpha[1][1])

# for char in alpha:
#     print(char)
#     for c in char:
#         if c == "e":
#             print(c)



# a = [2,4,6,5]
# b = [1,3,5,3]

# total = [0,0,0,0]

# def matrix_one_d():
#     print(len(a))

#     if len(a) == len(b):
#         for i in range(len(a)):
#             total[i] = a[i] + b[i]

#     else:
#         print("Not equal")

#     print(total)

# matrix_one_d()

# nums = [2,4,6,8]

# sum = 0
# total = []

# for i in range(len(nums)):
#     sum += nums[i]
#     total.append(sum)

# print(total)


# a = [
#     [1,2,3], 
#     [4,5,6],
#     [3,4,5]
# ]

# b = [
#     [7,8,9],
#     [1,2,3],
#     [3,4,5]
# ]



# print("a", a)

# print("a / 1st row", a[0])
# print("a / 2nd row", a[1])
# print("a / length", len(a))
# print("a / 1st row col value", len(a[0]))
# print("a / 2nd row col value", len(a[1]))

# print("-------------------")
# print("b", b)

# print("b / 1st row", b[0])
# print("b / 2nd row", b[1])
# print("b / length", len(b))
# print("b / 1st row col value", len(b[0]))
# print("b / 2nd row col value", len(b[1]))

# total = []

# def two_d_matrix():

#     if len(a) == len(b):
            
#             for i in range(len(a)):
#                 if len(a[i]) == len(b[i]):
#                     row_sum = []

#                     for j in range(len(a[i])):
#                         row_sum.append(a[i][j] + b[i][j])

#                     total.append(row_sum)

#                 else:
#                     print("Not same")
            
#             print("-------------------")
#     print(total)

# two_d_matrix()


'''
20. Tougher Intermediate: Matrix Addition 
Write a program that hardcodes two 3x3 matrices as lists of lists, 
uses nested for loops with if (to check dimensions implicitly), 
adds them element-wise, and prints the result matrix.
'''

matrix_1 = [[1,2,3],
            [4,5,6],
            [7,8,9]]

matrix_2 = [[9,8,7],
            [61,15,4],
            [3,12,1]]

print()
print("1st matrix =", matrix_1)
print("1st row(len) =", len(matrix_1))
print()
print("2nd matrix =", matrix_2)
print("2nd row(len) =", len(matrix_2))
print()
print()

print("1m/1st row =", matrix_1[0])
print("1st row[1] col count", len(matrix_1[0]))
print()
print("1m/2nd row =", matrix_1[1])
print("1st row[2] col count", len(matrix_1[1]))
print()
print("1m/3rd row =", matrix_1[2])
print("1st row[3] col count", len(matrix_1[2]))
print()
print()

print("2m/1st row =", matrix_2[0])
print("2nd row[1] col count", len(matrix_2[0]))
print()
print("2m/2nd row =", matrix_2[1])
print("2nd row[2] col count", len(matrix_2[1]))
print()
print("2m/ row[3]", matrix_2[2])
print("2nd row[3] col count", len(matrix_2[2]))
print()
print()

total = []

def three_d_matrix():
  
    if len(matrix_1) == len(matrix_2):  # to check the rows

        for col in range(len(matrix_1)):
            if len(matrix_1[col]) == len(matrix_2[col]):    # to check the columns

                row_sum = []
                
                for col_add in range(len(matrix_1[col])):
                    row_sum.append(matrix_1[col][col_add] + matrix_2[col][col_add])   # to add the values
                
                total.append(row_sum)

            else:
                return "Column doen't match"
    else:
        return f"Row doesn't match : {matrix_1} not equal to {matrix_2}"
    
    return total

final_result = three_d_matrix()
print(final_result)
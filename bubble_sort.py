'''
19.  Tougher Intermediate: Bubble Sort 
Write a program that takes 5 integers (use a loop to input into a list), 
then uses nested for loops with if to perform bubble sort and 
print the sorted list.
'''


def bubble_sort():

    count = 5
    num_list = []
    

    while count > 0:
        user_input = int(input("Enter num :"))
        num_list.append(user_input)
        count -= 1

    swapped = True
    
    while swapped:
        swapped = False
        
        for index, value in enumerate(num_list):
            if index < len(num_list) - 1:
                if num_list[index] > num_list[index+1]:
                    num_list[index], num_list[index+1] = num_list[index+1], num_list[index]
                    swapped = True
    print(num_list)

bubble_sort()

    
 

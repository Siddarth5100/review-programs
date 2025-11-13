'''
18.  Tougher Intermediate: Binary Search Simulation
Write a program that hardcodes a sorted list [1,3,5,7,9,11,13], 
takes a target number, and uses a while loop with if to perform binary search. 
Print index if found, else “Not found”.
'''

def binary_search():

    num_list = [1,3,5,7,9,11,13,22,32,43,54,65,76,87,98,100]

    search_for = 11

    start = 0

    end = len(num_list) - 1
    
    mid_index = (start + end) // 2

    mid_value = num_list[mid_index]

    while start <= end:

        if search_for == mid_value:
            return f"Number found : {search_for} = {mid_value} at index {mid_index}"
        
        elif search_for < mid_value:
            end = mid_index - 1
            mid_index = (start + end) // 2
            mid_value = num_list[mid_index]

        elif search_for > mid_value:
            start = mid_index + 1
            mid_index = (start + end) // 2
            mid_value = num_list[mid_index]
    
    else:
        return f"Number not found : {search_for}"
        

print(binary_search())



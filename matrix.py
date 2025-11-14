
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
# max_of _three_numbers

def max_numbers():
    num_1 = int(input("Enter the number :"))
    num_2 = int(input("Enter the number :"))
    num_3 = int(input("Enter the number :"))


    if num_1 > num_2:
        if num_1 > num_3:
            print("greater number:", num_1)
        else:
            print("greater number:", num_3)
    else:
        if num_2 > num_3:
            print("greater number:", num_2)
        else:
            print("Greater number:", num_3)

max_numbers()
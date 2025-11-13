def perfect_number():
    input_num = int(input("Enter the number :"))

    sum_count = 0

    for num in range(1,input_num):
        if input_num % num == 0:
            sum_count += num

    if sum_count == input_num:
        print("Perfect number")
    else:
        print("No")


perfect_number()
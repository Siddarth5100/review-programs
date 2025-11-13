# leap year

def leap_year(year):
    if year % 400 == 0:
        return "It is a leap year", year
    elif year % 100 == 0:
        return "It is not a leap year", year
    elif year % 4 ==0:
        return "It is a leap year", year
    else:
        return "It is not a leap year", year

result = leap_year(1300)
print(result)


# def leap_year():
#     year = int(input("Enter the year: "))
    
#     print("Entered year: ", year)

#     if year % 400 == 0:
#         print("It is a leap year: ", year)
#     elif year % 100 == 0:
#         print("It is not a leap year: ", year)
#     elif year % 4 == 0:
#         print("It is a leap year: ", year)
#     else:
#         print("It is not a leap year: ", year)

# leap_year()

# grade_calculation

def grade_calculation():
    
    while True:
        mark = float(input("Enter the number:"))

        if mark < 0 or mark > 100:
            print("Please enter mark from 0 to 100")
        else:
            break

    if mark >= 90:
        return "Grade A"
    elif mark >= 80:
        return "Grade B"
    elif mark >= 70:
        return "Grade C"
    elif mark >= 60:
        return "Grade D"
    else:
        return "Grade F"
    
print(grade_calculation())
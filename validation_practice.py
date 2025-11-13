# # person's age

# def get_age():
    
#     age_input = input("Enter your age : ")
#     print("Age :", age_input)

#     if age_input == "":
#         print("Null values not allowed")
#         return 
    
#     if not age_input.isdigit():
#         print("Please enter digits only")
#         return
    
#     try:
#         user_age = int(age_input)
#     except ValueError:
#         print(user_age)

#     if user_age > 120:
#         print("age exceeds check once")
#         return
    
#     if user_age < 0:
#         print("Enter the age only positive numbers")
#         return


# get_age()

#count vowels

# def count_vowels():

#     vowels = "aeiou"
#     print(vowels)

#     count = 0

#     user_input = input("Enter the input :")
#     print(user_input)

#     if user_input.strip() == "":
#         print("Empty input not allowed")
#         return
    
#     text = user_input.lower()
#     print(text, type(text))

#     for vowel in text:
#         if vowel in vowels:
#             count +=1
    
#     print(f"total vowels in '{user_input}':{count}")


# count_vowels()


#count_vowels_v2

# def count_vowels_v2():

#     vowels = "aeiou"
#     # print(vowels)

#     count = 0

#     user_input = input("Enter the input :")
#     # print(user_input)

#     if user_input.strip() == "":
#         print("Empty input not allowed")
#         return
    
#     text = user_input.lower()
#     # print(text, type(text))

#     vowel_count = {}

#     for vowel in text:
#         if vowel in vowels:
#             if vowel in vowel_count:
#                 vowel_count[vowel] +=1
#             else:
#                 vowel_count[vowel] = 1

#     total = sum(vowel_count.values())
#     print("total count :", total)
    
#     print(f"total vowels in '{user_input}':{vowel_count}")


# count_vowels_v2()


# count consonants in a string

def string_consonants():

    string_consonants = input("Enter the input here :")

    if string_consonants.strip()== "" :
        print("Input should not be empty")

    text = string_consonants.lower()

    vowels = "aeiou"

    count = 0

    for char in text:
        if char.isalpha():
            if char not in vowels:
                count += 1

    print(count)


string_consonants()
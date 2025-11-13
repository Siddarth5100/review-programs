'''
4. Intermediate: Vowel or Consonant Write 
a program that takes a single character as input, 
checks if it's a letter using if, and then uses elif 
to determine if it's a vowel (a,e,i,o,u - case insensitive) or consonant.
 Print accordingly, or “Not a letter” if invalid. will do this
'''

# vowel or consonant

def check_vowel_constant():

    vowels = ["a","e","i","o","u"]

    character = input("Enter here :")
    # print(character) # for debugging the user input

    if len(character) != 1:
        print("Please enter only one character")
        return

    if not character.isalpha():
        print("Not a letter!")
    
    else:
        lower_char = character.lower()
        # print(lower_char) # for debugging 
        if lower_char in vowels:
            print("It is a vowel")
        else:
            print("It is a consonant")


check_vowel_constant()


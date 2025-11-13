'''
15.Intermediate: Number Guessing Game with Attempts
Write a program with a hardcoded secret number (42).
Use a while loop to allow the user up to 5 guesses, with if-elif hints
(“Too low”, “Too high”). Print win or lose message.
'''

def guess_number():
    guess = int(input("Enter the number here:"))

    number = 42
    attempt = 0

    while attempt < 5:
        
        if guess > number:
            print("high")
        elif guess < number:
            print("low")
        elif guess == number:
            print("won")
        else:
            print("Loose")

        attempt = attempt +1


guess_number()
'''
13. Intermediate: Prime Factors 
Write a program that takes an integer n (>1),
uses a while loop with if to find and print all its prime factors 
(dividing by 2 first, then odd numbers up to sqrt(n)).
'''

def prime_factors():
    number = int(input("Enter the number: "))
    prime_factor = []

    while number % 2 == 0:
        prime_factor.append(2)
        number = number // 2

    divisor = 3

    while divisor * divisor <= number:
        if number % divisor == 0:
            prime_factor.append(divisor)
            number = number / divisor

        else:
            divisor += 1

    return prime_factor
    

print(prime_factors())


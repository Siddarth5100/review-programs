'''
11.  Intermediate: GCD of Two Numbers
Write a program that takes two integers a and b, 
and uses a while loop (Euclidean algorithm) with if 
to find and print their Greatest Common Divisor.
'''

# GCD of two numbers

def gcd_numbers(a,b): 
   
    if a < b:       
        temp = a
        a = b
        b = temp

    while b != 0:
        remainder = a % b
        a = b
        b = remainder
    print("GCD:", a)


gcd_numbers(15,10)


# 15 / 10 = q = 1; r =5 
# 10 / 5 = q = 2; r =0

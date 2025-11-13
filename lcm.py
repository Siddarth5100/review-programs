def lcm_num(a,b):

    num_1 = a
    num_2 = b

    if a < b:
        temp = a
        a = b
        b = temp 

    while b != 0:
        remainder = a % b
        a = b
        b = remainder
    print("gcd", a)

    lcm = (num_1*num_2) / a
    print("lcm",int(lcm))


lcm_num(10,15)
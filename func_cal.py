def add(a, b):
    return (a+b)
def substraction(a, b):
    return (a-b)
def multiply(a, b):
    return (a*b)
def division(a, b):
    return (a/b)

while True:

    a = float(input('Enter Your First Num: '))
    b = float(input('Enter Your Second Num: '))
    x = input('enter opt: ')

    if a == 0:
        print('First Number Should not be 0')
        break

    elif x == 'x':
        t_summ = add(a, b)
        print(t_summ)

    elif x == 'y':
        t_sub = substraction(a, b)
        print(t_sub)

    elif x == 'z':
        t_mult = multiply(a, b)
        print(t_mult)

    elif x == 'o':
        if b != 0:
            t_div = division(a, b)
            print(t_div)
        else:
            continue
    else:
        print("invalid")
        break


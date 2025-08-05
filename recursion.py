def factorial(n):
    i = 0
    while True:
        i += 1
       
        if n == 0 or n == 1:
            return 1
        else:
            return n * factorial(n-1)
a = int(input("Enter Your Num: "))
print(factorial(a))
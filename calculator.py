# instruction for Calculator

# print("Press A for Add")
# print("Press S for Substruction")
# print("Press D for Division")
# print("Press M for Multiplication")

# a = float(input("Enter Num-I: "))
# b = float(input("Enter Numb-II: "))

# x = input("operation : ")
# p = x.lower()

# if p == 'a':

#     for i in range(1, 10):
#         a += 1
#         result = a+b
#         print(f"{a} + {b} = {result}")

# elif p == 's':

#     for i in range(1, 10):
#         a += 1
#         result = a-b
#         print(f"{a} - {b} = {result}")

# elif p == 'd':
#     if b != 0:

#         for i in range(1, 10):
#             a += 1
#             result = a/b
#             print(f"{a} / {b} = {result}")
#     else:
#         print('Invalid!')

# elif p == 'm':

#     for i in range(1, 10):
#         a += 1
#         result = a*b
#         print(f"{a} X {b} = {result}")
        
# else:
#     print('Follow Operation Instruction!')

print("Press A for Add")
print("Press S for Substruction")
print("Press D for Division")
print("Press M for Multiplication")

while True:
    
 a = float(input("Enter Num-I: "))
 b = float(input("Enter Numb-II: "))

 x = input("operation : ")
 p = x.lower()

 if p == 'a':

    for i in range(0, 10):
        result = a+b
        print(f"{a} + {b} = {result}")
        a += 1

 elif p == 's':

    for i in range(0, 10):
        result = a-b
        print(f"{a} - {b} = {result}")
        a += 1

 elif p == 'd':
    if b != 0:

        for i in range(0, 10):
            result = a//b
            print(f"{a} / {b} = {result}")
            a += 1
    else:
        print('Invalid!')

 elif p == 'm':

    for i in range(0, 10):
        a += 1
        result = a*b
        print(f"{a} X {b} = {result}")
        
 else:
    print('Follow Operation Instruction!')
   
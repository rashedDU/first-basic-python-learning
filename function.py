
def addition(*a):
    return sum(a)
#     print(sum(a))

num = []

# for i in range(3):
#     num1 = float(input(f'Enter A Number {i + 1} :'))
#     num.append(num1)
i = 0
while True:
    i += 1
    num1 = float(input(f'Enter A Number :'))
    if num1 != 0:
        num.append(num1)
    if num1 == 0:
      break

result = addition(*num)

print(result)
# print(addition(*num))
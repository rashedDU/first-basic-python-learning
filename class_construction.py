# class Studnet:
#     def __init__(self,name,age):
#         self.x = name
#         self.y = age
#         # print(self.x,self.y)
# student = Studnet('Rahim',45)

# print(student.x)
# print(student.y)


class Namta:
    def __init__(self,num):
        for i in range(1,11):
            print(f"{num} X {i} = {num* i}")

num2 = int(input('Enter A Number :'))
namta = Namta(num2)
Namta(num2)

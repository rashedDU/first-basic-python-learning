# class Student:
#     def __init__(self,name):
#         self.x = name
#         print(f"{self.x} has been Created")
    
#     def __del__(self):
#         print(f"{self.x} has been Destroyed")

# student = Student('Rahim')

class Logger:
    def __init__(self,filename):
        self.file = open(filename,'w')
        self.file.write("This is Our Test Case.")
        print("Write Started")
    
    def log(self,masssage):
        self.file.write(masssage + '\n')
    
    def __del__(self):
        self.file.write('End' + '\n')
        self.file.close()
        print('File Has Been Closed')

loger = Logger('new_name.txt')
# loger.log('This is The Masages')
# del loger

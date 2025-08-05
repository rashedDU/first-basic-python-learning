class Parent:
    a = 10
    b = 15
    def myfunc(self):
        print('Hello')

class Child(Parent):
    x = 34
    y = 4554
    def myfun_2(self):
        print('World')


parent = Parent()

child = Child()

child.myfunc()
# Example 1
'''class A:
    def demo(self):
        print("Hello A")

class B(A):
    def demo(self):
        print("Hello B")
        super().demo()

class C(B):
    def demo(self):
        super().demo()
        print("Hello C")

obj=C()
obj.demo()'''

# Example 2
class Computer:

    def __init__(self):
        self.__maxprice=900

    def sell(self):
        print("selling price:{}".format(self.__maxprice))   

    def setMaxPrice(self,price):
        self.__maxprice=price

c=Computer()
c.sell()

c.__maxprice=1000
c.sell()

c.setMaxPrice(1000)
c.sell()

# Example 3
class A:
    def __init__(self):
        print("Hello A")

obj=A()   

# Example 4
class A:
    age=10
    def __init__(self):
        print("Hello A")

objA=A()
obj.age=25
print(objA.age)        
    




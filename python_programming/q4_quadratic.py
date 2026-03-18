import math
a=int(input("enter a:"))
b=int(input("enter b:"))
c=int(input("enter c:"))

d= b*b - 4*a*c

if(d>0):
    r1= (-b+ math.sqrt(d))/ (2*a)
    r2= (-b- math.sqrt(d))/ (2*a)
    print("Roots are real and uneqal")
    print("roots are:",r1,r2)

elif(d==0):  
    r=-b/ (2*a)
    print("Roots are equal")  
    print("roota are:",r)
else:
    real = -b / (2*a)
    imag = math.sqrt(-d) / (2*a)
    print("Complex roots")
    print("Root1 =", real, "+", imag, "i")
    print("Root2 =", real, "-", imag, "i")


    
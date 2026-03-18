int_wall = int(input("Enter number of int walls: "))
ext_wall = int(input("Enter number of ext walls: "))
total_cost=0
for i in range(int_wall):
    temp=float(input())
total_cost +=(temp*18)   

for i in range(ext_wall):
    temp=float(input())
total_cost +=(temp*12)
print(total_cost)     
print("Total estimated cost:",total_cost,"INR")

        

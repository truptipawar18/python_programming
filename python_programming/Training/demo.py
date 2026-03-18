'''a=[2,3,5,15]
a=list(map(int,input().split()))
print(a)
for i in a:
    if i%3==0 and i%5==0:
        print("THREEFIVE")
    elif i%3==0:
        print("THREE")  
    elif i%5==0:
        print("FIVE") 
    elif i%5==0 and i%3==0:
        print("THREEFIVE")     '''

'''n=int(input())
if(n%2==0):
    print(n*2)
else:
    print((n+1)*2)  '''

a=list(map(int,input().split()))
max_num = a[0]   

for i in a:
    if i > max_num:
        max_num = i

print(max_num)    

        

        


  





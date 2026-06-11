n=int(input("Enter n:"))
f=0
if n>1:
    for i in range(1,n+1):
        if n%i==0:
            f=f+1
if f==2:
    print("Prime number")
else:
    print("Not Prime number")
        


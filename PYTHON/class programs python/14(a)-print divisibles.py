n=int(input("Enter n:"))
for i in range(2,n+1,1):
    if n%i==0:
        if i!=n:
            print("Divisibles are =",i)
        


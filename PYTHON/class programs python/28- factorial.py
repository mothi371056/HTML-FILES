def fact(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
n=int(input("Enter n:"))
c=fact(n)
print("Factorial of %d is %d"%(n,c))

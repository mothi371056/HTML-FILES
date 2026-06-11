sum=0
n=int(input("Enter n value:"))
print("Enter "+str(n)+" Numbers:")
for i in range(n):
    num=int(input())
    sum=sum+num
print("Sum of " +str(n)+ " Numbers = "+str(sum))


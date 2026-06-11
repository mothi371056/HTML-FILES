n=int(input("Enter no. of values:"))
d={}
for i in range(n):
    k=input("Enter key:")
    v=input("Enter value:")
    d[k]=v
print(d)
print("Key  :  Value")
for key,value in d.items():
    print(key,"\t :",value)

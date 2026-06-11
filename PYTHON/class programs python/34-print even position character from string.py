str=input("Enter a string:")
print("Even position characters in the string are :",end="")
for i in range(len(str)):
    if i%2==0:
        print(str[i],end="")

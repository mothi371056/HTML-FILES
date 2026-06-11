s=input("Enter the string:")
d={}
for c in s:
    if c in d:
        d[c]=d[c]+1
    else:
        d[c]=1
print("char  :  No. of times")
print("---------------------")
for key,value in d.items():
    print(key,"\t :",value)

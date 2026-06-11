s=input("Enter a string:")
l=s.split()
print(l)
d={}
for w in l:
    if w in d:
        d[w]=d[w]+1
    else:
        d[w]=1
print("Key : Value")
print("-----------")
for key,value in d.items():
    print(key,"\t :",value)
    

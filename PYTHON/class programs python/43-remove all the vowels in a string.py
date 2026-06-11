l={'a','e','i','o','u'}
s=input("Enter a string:")
s1=""
for i in s:
    if i not in l:
        s1=s1+i
print(s1)

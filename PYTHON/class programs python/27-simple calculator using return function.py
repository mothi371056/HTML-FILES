
def add(a,b):
    return(a+b)
def sub(a,b):
    return(a-b)
def mul(a,b):
    return(a*b)
def div(a,b):
    return(a/b)
print("1.Add, \n2.Sub, \n3.Multiply, \n4.Divide")
op=input("Enter the operator [+,-,*,/]:")
a=int(input("Enter number 1:"))
b=int(input("Enter number 2:"))
if(op=="1"):
    c=add(a,b)
    print(c)
elif(op=="2"):
    d=sub(a,b)
    print(d)
elif(op=="3"):
    e=mul(a,b)
    print(e)
elif(op=="4"):
    f=div(a,b)
    print(f)
else:
    print("Invalid operator")

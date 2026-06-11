op=input("Enter the operator [+,-,*,/]:")
a=int(input("Enter number 1:"))
b=int(input("Enter number 2:"))
def add(a,b):
    c=a+b
    print("Sum of %d and %d is %d"%(a,b,c))
def sub(a,b):
    c=a-b
    print("Difference of %d and %d is %d"%(a,b,c))
def mul(a,b):
    c=a*b
    print("Product of %d and %d is %d"%(a,b,c))
def div(a,b):
    c=a/b
    print("Quotient of %d and %d is %d"%(a,b,c))
if(op=='+'):
    add(a,b)
elif(op=='-'):
    sub(a,b)
elif(op=='*'):
    mul(a,b)
elif(op=='/'):
    div(a,b)
else:
    print("Invalid operator")

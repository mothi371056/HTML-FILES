op=input("Enter the operator [+,-,*,/]:")
a=int(input("Enter number 1:"))
b=int(input("Enter number 2:"))
def add():
    c=a+b
    print("Sum of %d and %d is %d"%(a,b,c))
def sub():
    c=a-b
    print("Difference of %d and %d is %d"%(a,b,c))
def mul():
    c=a*b
    print("Product of %d and %d is %d"%(a,b,c))
def div():
    c=a/b
    print("Quotient of %d and %d is %d"%(a,b,c))
if(op=='+'):
    add()
elif(op=='-'):
    sub()
elif(op=='*'):
    mul()
elif(op=='/'):
    div()
else:
    print("Invalid operator")

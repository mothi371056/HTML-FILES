n=int(input("Enter the number of elements:"))
elements=[]
even=0
odd=0
for i in range(n):
    element=float(input("Enter :"))
    elements.append(element)
for i in elements:
    if i%2==0:
        even=even+1
    else:
        odd=odd+1
print("The count of even numbers are:",even)
print("The count of odd numbers are:",odd)
        


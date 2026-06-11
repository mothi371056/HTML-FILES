l1=[]
l2=[]
n1=int(input("Enter no.of element for 1st list:"))
for i in range(1,n1+1):
    b=int(input("Enter element:"))
    l1.append(b)
n2=int(input("Enter no. of elements for 2nd list:"))
for i in range(1,n2+1):
    d=int(input("Enter elements:"))
    l2.append(d)
l3=l1+l2
l3.sort()
print("Sorted list is:",l3)


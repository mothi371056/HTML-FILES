a=float(input("Enter the purchase amount:"))
if a>1000:
    dis=5
elif a>=1000 and a<2500:
    dis=10
elif a>=5000 and a<10000:
    dis=15
elif a>10000:
    dis=20
else:
    dis=0
dis=dis/100*a
net=a-dis
print("The net amount after discount:",net)




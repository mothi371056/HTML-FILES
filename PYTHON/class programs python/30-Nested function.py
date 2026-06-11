def f1():
    print("Inside f1")
    f2()
    print("End of f1")
def f2():
    print("Inside f2")
    f3()
    print("End of f2")
def f3():
    print("Inside f3")
    print("End of f3")
    
print("Inside function main")
f1()
print("End of main")

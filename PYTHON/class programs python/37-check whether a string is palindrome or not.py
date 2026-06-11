s=input("Enter a string:")
is_pali=True
length=len(s)
for i in range(length//2):
    if s[i]!=False:
        break
if is_pali:
    print("It is a palindrome")
else:
    print("It is not a palindrome")

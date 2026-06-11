s=input("Enter a string:")
def is_pali(substring):
    return substring==substring[::-1]
count=0
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        if is_pali(s[i:j]):
            count+=1
print("No. of palindrome:",count)

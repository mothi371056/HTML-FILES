s=input("Enter a string:")
alpha_count=0
num_count=0
special_count=0
for char in s:
    if char.isalpha():
        alpha_count+=1
    elif char.isdigit():
        num_count+=1
    else:
        special_count+=1
print("No. of Alphabets:",alpha_count)
print("No. of Numeric characters:",num_count)
print("No. of special characters:",special_count)

s=input("Enter a string:")
converted_string=""
for char in s:
    if char.islower():
        converted_string+=char.upper()
    elif char.isupper():
        converted_string+=char.lower()
    else:
        converted_string+=char
print("Converted string:",converted_string)

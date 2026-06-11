def segregate_elements(input_string):
    integers=[]
    strings=[]
    special_symbols=[]
    for char in input_string:
         if char.isdigit():
             integers.append(char)
         elif char.isalpha():
             strings.append(char)
         else:
             special_symbols.append(char)   
    return integers,strings,special_symbols
input_string=input("Enter a string:")
integers,strings,special_symbols=segregate_elements(input_string)
print("Integers:",integers)
print("Strings:",strings)
print("Special symbols:",special_symbols)

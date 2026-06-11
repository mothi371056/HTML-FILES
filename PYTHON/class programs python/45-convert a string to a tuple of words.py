input_str=input("Enter a string:")
word=''
word_list=[]
for char in input_str:
    if char=='':
        word_list.append(word)
        word=''
    else:
        word+=char
if word:
    word_list.append(word)
word_tuple=tuple(word_list)
print("Tuple of words:",word_tuple)
    

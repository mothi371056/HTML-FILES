s=input("Enter a string:")
words=s.split()
odd_position_words=[]
even_position_words=[]
for i in range(len(words)):
    if (i%2==0):
        even_position_words.append(words[i])
    else:
        odd_position_words.append(words[i])
even_position_concatenated="".join(even_position_words)
odd_position_concatenated="".join(odd_position_words)
print("Concatenated even position words : ",even_position_concatenated)
print("Concatenated odd position words : ",odd_position_concatenated)

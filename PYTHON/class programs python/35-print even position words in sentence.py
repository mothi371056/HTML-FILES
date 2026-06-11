s=input("Enter a sentence:")
words=s.split()
print("Even position word in sentence are:",end="")
for i in range(len(words)):
    if i%2==0:
        print(words[i],end="")

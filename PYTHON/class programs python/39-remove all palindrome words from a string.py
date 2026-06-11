s=input("Enter a sentence:")
words=s.split()
non_palindrome(words):
    return word==word[::-1]
for word in words:
    if not is_palindrome(word):
        non_palindrome_words.append(word)
new_sentence="".join(non_palindrome_words)
print("Sentence without palindrome words:",new_sentence)

def has_numeric_or_special_chars(sentence):
    # Split the sentence into words
    words = sentence.split()

    # Check each word for the presence of numeric or special characters
    for word in words:
        if not word.isalnum():
            return True  # Return True if any word contains non-alphanumeric characters

    return False  # Return False if no word contains non-alphanumeric characters

#Test the function
s1 = "This is a test sentence with no special characters"
s2 = "This sentence contains a special character: $"
s3 = "This sentence contains a numeric character: 123"

print(has_numeric_or_special_chars(s1))  
print(has_numeric_or_special_chars(s2))  
print(has_numeric_or_special_chars(s3))  

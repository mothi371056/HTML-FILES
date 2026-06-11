'''start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))
prime=[]
not_prime=[]
for n in range(start ,end+1 ,1):
    f=0
    for i in range(1, n//2 ,1):
        if n%i==0:
            f=f+1
    if f==1:
        prime.append(n)
    else:
        not_prime.append(n)
print("Prime numbers : ",prime)
print("Not Prime numbers : ",not_prime)'''


'''def has_numeric_or_special_chars(sentence):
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
print(has_numeric_or_special_chars(s3))  '''

'''maximum=lambda x,y : max(x,y)
n1=int (input("enter the number:"))
n2=int (input("enter the number:"))
print("maximum of ",n1,"and",n2,"is",maximum(n1,n2))'''
def is_prime(n):
    if n<=1:
        return false
    if n==2:
        return true
    if n%2==0:
        return false
    for i in rang(3,int(n**0.5)+1,2):
        if n%i==0:
            return false
        return true
    def filter_prime(numbers):
        return[num for num in numbers if is_prime(num)]
numbers=[int(x)for x in input("enter the list separated by space:")]
prime_numbers =[ filter_prime(numbers).split()]
prime("prime number in the list:",prime_numbers)
                                  


input_list = input("Enter a list of numbers separated by spaces: ").split()
input_list = [int(num) for num in input_list]
prime_list = []
for num in input_list:
    if num > 1:
        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
            if is_prime:hfs
                prime_list.append(num)
print("Prime numbers in the list:", prime_list)


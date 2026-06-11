def remove_duplicates(l):
    unique_items = set(l)
    unique_list = list(unique_items)
    return unique_list

original_list = [1, 2, 3, 4, 2, 3, 5, 6, 6]
print("Original List:", original_list)
unique_list = remove_duplicates(original_list)
print("List after Duplicates Removed:", unique_list)

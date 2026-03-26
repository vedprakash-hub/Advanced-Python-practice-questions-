#  Remove duplicates from a list (without set).
def remove_duplicates(lst):
    unique_lst = []
    for item in lst:
        if item not in unique_lst:
            unique_lst.append(item)
    return unique_lst
input_list = [1, 2, 3, 2, 4, 1, 5]
unique_list = remove_duplicates(input_list)
print("Input list:", input_list)
print("List after removing duplicates:", unique_list)

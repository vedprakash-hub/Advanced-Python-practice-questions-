#  Find minimum and maximum in a list 
def find_min_max(lst):
    if not lst:
        return None, None
    min_val = max_val = lst[0]
    for num in lst[1:]:
        if num < min_val:
            min_val = num
        elif num > max_val:
            max_val = num
    return min_val, max_val
input_list = [3, 1, 4, 1, 5, 9, 2, 6]
min_value, max_value = find_min_max(input_list)
print("Input list:", input_list)
print("Minimum value:", min_value)
print("Maximum value:", max_value)

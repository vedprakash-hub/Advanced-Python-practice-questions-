#  Rotate a list by k positions. 
def rotate_list(lst, k):
    k = k % len(lst)  
    return lst[-k:] + lst[:-k]


original_list = [1, 2, 3, 4, 5]
k = 2
rotated_list = rotate_list(original_list, k)
print("Original list:", original_list)
print("List after rotating by", k, "positions:", rotated_list)

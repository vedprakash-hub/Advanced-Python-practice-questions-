#  Find the second largest number in a list. 
def find_second_largest(lst):
    if len(lst) < 2:
        return None
    first = second = float('-inf')
    for num in lst:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num
    return second if second != float('-inf') else None
input_list = [3, 1, 4, 1, 5, 9, 2, 6]
second_largest = find_second_largest(input_list)
print("Input list:", input_list)
print("Second largest number:", second_largest)

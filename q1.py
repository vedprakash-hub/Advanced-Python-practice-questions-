#  Find the largest element in a list.
def find_largest(lst):
    if not lst:
        return None  

    largest = lst[0]  

    for num in lst:
        if num > largest:
            largest = num  

    return largest

numbers = [3, 7, 2, 9, 5]
largest_number = find_largest(numbers)
print("The largest number is:", largest_number)
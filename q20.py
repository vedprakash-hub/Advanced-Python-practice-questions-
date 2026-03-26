#  Find all pairs with a given sum. 
def find_pairs_with_sum(lst, target_sum):
    num_set = set()
    pairs = set()
    for num in lst:
        complement = target_sum - num
        if complement in num_set:
            # Add the pair in a sorted order to avoid duplicates
            pairs.add((min(num, complement), max(num, complement)))
        num_set.add(num)
    return list(pairs)

numbers = [2, 4, 3, 5, 6, -2, 7, 8, 9]
target = 7
result = find_pairs_with_sum(numbers, target)
print("Numbers:", numbers)
print("Target sum:", target)
print("Pairs with the given sum:", result)

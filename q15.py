#  Find the intersection of two lists.
def intersection(list1, list2):
    set1 = set(list1)
    set2 = set(list2)
    return list(set1.intersection(set2))
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
intersection_result = intersection(list1, list2)
print("List 1:", list1)
print("List 2:", list2)
print("Intersection of the two lists:", intersection_result)

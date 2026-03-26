#  Count frequency of elements in a list. 
def count_frequency(lst):
    frequency = {}
    for item in lst:
        if item in frequency:
            frequency[item] += 1
        else:
            frequency[item] = 1
    return frequency
input_list = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
frequency_count = count_frequency(input_list)
print("Input list:", input_list)
print("Frequency of elements:", frequency_count)

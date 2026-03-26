#  Find the first non-repeating character. 
def first_non_repeating_character(s):
    char_count = {}
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    for char in s:
        if char_count[char] == 1:
            return char
    return None
input_string = "swiss" 
result = first_non_repeating_character(input_string)
print("Input string:", input_string)
print("First non-repeating character:", result)

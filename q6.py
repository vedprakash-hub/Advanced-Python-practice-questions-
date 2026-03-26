#  Check if a string is a palindrome.
def is_palindrome(s):
    cleaned_string = ''.join(s.split()).lower()
    return cleaned_string == cleaned_string[::-1]

input_string = "A man a plan a canal Panama"
is_pal = is_palindrome(input_string)
print("Input string:", input_string)
print("Is palindrome:", is_pal)

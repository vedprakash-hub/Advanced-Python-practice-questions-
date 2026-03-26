#  Check if two strings are anagrams. 
def are_anagrams(str1, str2):
    return sorted(str1) == sorted(str2)
string1 = "listen"
string2 = "silent"
anagram_result = are_anagrams(string1, string2)
print("String 1:", string1)
print("String 2:", string2)
print("Are the two strings anagrams?", anagram_result)

#  Count words in a sentence.
def count_words(sentence):
    words = sentence.split()
    return len(words)
input_sentence = "Hello world, this is a test."
word_count = count_words(input_sentence)
print("Input sentence:", input_sentence)
print("Number of words:", word_count)

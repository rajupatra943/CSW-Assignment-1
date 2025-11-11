import string

#                                                                                  Get input from the user
sentence = input("Enter a sentence: ")

#                                                                            Remove punctuation and convert to lowercase
cleaned = sentence.translate(str.maketrans('', '', string.punctuation)).lower()

#                                                                                   Split into words
words = cleaned.split()

#                                                                                   Count word frequencies
freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1

#                                                                                  Display sorted word frequencies
for word in sorted(freq):
    print(f"{word}: {freq[word]}")
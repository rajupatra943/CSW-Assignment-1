import string

sentence = input("Enter a sentence: ")
separator = input("Enter a separator: ")

# Remove punctuation
for char in string.punctuation:
    sentence = sentence.replace(char, "")
# Split into words and sort in reverse alphabetical order
words = sentence.split()
words.sort(reverse=True, key=str.lower)

# Join words using the specified separator
result = separator.join(words)
print("Output:", result)



###other anup method easy way :---------------

s = input("Enter a sentence: ")
op = input("Enter a separator: ")
s1=''
for ch in s:
    if ch.isalpha() or ch.isspace():
        s1 += ch
    else:
        s1+=''
s2=s1.split()
s3=sorted(s2,reverse=True)
print(op.join(s3))

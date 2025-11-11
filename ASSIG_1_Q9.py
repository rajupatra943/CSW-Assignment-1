#                                                          Get input from the user
text = input("Enter a sentence: ")

#                                                        Remove extra spaces and format the text
text = " ".join(text.split())
text = text.title()
text_upper = text.upper()

#                                                                 Define vowels to count
vowels = "AEIOU"

#                                                                  Display processed text
print("Processed text:", text_upper)
print("Vowel count:")

#                                                                 Count and display each vowel
for v in vowels:
    print(f"{v}: {text_upper.count(v)}")
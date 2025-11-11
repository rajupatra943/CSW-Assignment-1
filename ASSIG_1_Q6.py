text = input("Enter a string: ")

text = text[::-1]
chars = list(text)
for i in range(0, len(chars) - 1, 2):
    chars[i], chars[i + 1] = chars[i + 1], chars[i]
encrypted = ''.join(chars)
print("Encrypted:", encrypted)

chars = list(encrypted)
for i in range(0, len(chars) - 1, 2):
    chars[i], chars[i + 1] = chars[i + 1], chars[i]
decrypted = ''.join(chars)[::-1]
print("Decrypted:", decrypted)
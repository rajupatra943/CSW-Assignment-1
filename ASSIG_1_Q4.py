def check_case_only(s):
    s = s.lower()
    return s == s[::-1]

def check_ignore_all(s):
    s = ''.join(c.lower() for c in s if c.isalnum())
    return s == s[::-1]

# Input
text = input("Enter a string: ")

# Output
print("First function:", "Palindrome" if check_case_only(text) else "Not a palindrome")
print("Second function:", "Palindrome" if check_ignore_all(text) else "Not a palindrome")

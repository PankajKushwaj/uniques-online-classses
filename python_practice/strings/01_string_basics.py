# Reverse a string
s = "hello world"
print(f"Reversed: {s[::-1]}")

# Count vowels and consonants
def count_vc(s):
    vowels = set("aeiouAEIOU")
    v = sum(1 for c in s if c in vowels)
    c = sum(1 for c in s if c.isalpha() and c not in vowels)
    return v, c

v, c = count_vc("Hello World")
print(f"Vowels: {v}, Consonants: {c}")

# Palindrome check
def is_palindrome(s):
    cleaned = "".join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]

print(is_palindrome("racecar"))
print(is_palindrome("A man a plan a canal Panama"))

# Anagram check
def are_anagrams(s1, s2):
    return sorted(s1.lower()) == sorted(s2.lower())

print(are_anagrams("listen", "silent"))  # True

# Most frequent character
def most_frequent(s):
    freq = {}
    for c in s:
        freq[c] = freq.get(c, 0) + 1
    return max(freq, key=freq.get)

print(most_frequent("programming"))  # g

# Remove duplicate characters preserving order
def remove_duplicates(s):
    seen = set()
    return "".join(c for c in s if not (c in seen or seen.add(c)))

print(remove_duplicates("programming"))  # progamin

# Run-length encoding
def rle_encode(s):
    if not s:
        return ""
    result, count = [], 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            result.append(s[i-1] + str(count))
            count = 1
    result.append(s[-1] + str(count))
    return "".join(result)

print(rle_encode("aaabbbcc"))  # a3b3c2

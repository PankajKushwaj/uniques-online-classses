# All permutations without itertools
def permutations(s):
    if len(s) <= 1:
        return [s]
    result = []
    for i, c in enumerate(s):
        rest = s[:i] + s[i+1:]
        for p in permutations(rest):
            result.append(c + p)
    return result

for p in permutations("abc"):
    print(p)

# Word frequency in sentence
sentence = "the quick brown fox jumps over the lazy dog the fox"
freq = {}
for word in sentence.split():
    freq[word] = freq.get(word, 0) + 1
print(dict(sorted(freq.items(), key=lambda x: -x[1])))

# Title case without built-in
def to_title_case(s):
    return " ".join(word[0].upper() + word[1:].lower() for word in s.split())

print(to_title_case("hello world from python"))

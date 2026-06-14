import os

# Write and read
def write_file(path, content):
    with open(path, "w") as f:
        f.write(content)

def read_file(path):
    with open(path, "r") as f:
        return f.read()

write_file("sample.txt", "Hello Python\nThis is file handling\nPython is great\nPython rocks")
print(read_file("sample.txt"))

# Word frequency
def word_frequency(path):
    freq = {}
    with open(path) as f:
        for line in f:
            for word in line.lower().split():
                word = word.strip(".,!?;:")
                freq[word] = freq.get(word, 0) + 1
    return dict(sorted(freq.items(), key=lambda x: -x[1]))

print(word_frequency("sample.txt"))
os.remove("sample.txt")

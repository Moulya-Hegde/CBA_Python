word = "banana"
freq = {}

for char in word:
    freq[char] = freq.get(char, 0) + 1

print("Character frequencies:", freq)

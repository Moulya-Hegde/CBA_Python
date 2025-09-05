paragraph = """Python is great and Python is easy to learn. 
Learning Python gives you power."""

words = paragraph.lower().replace(".", "").replace(",", "").split()

unique_words = set(words)

print("Unique words:", unique_words)
print("Count:", len(unique_words))

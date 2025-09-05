sentence=input("Enter a sentence: ")
words=sentence.lower().split()
sentence="".join(words)
print("Palindrome" if sentence==sentence[::-1] else "Not Palindrome")

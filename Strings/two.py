sentence=input("Enter a sentence: ")
count=0
for i in sentence:
    if i in 'aeiouAEIOU':
        count+=1
print("Number of vowels in the sentence:",count)
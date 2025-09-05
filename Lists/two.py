marks=[]
for i in range(5):
    marks.append(float(input(f"Enter marks for subject {i+1}: ")))
print("Highest marks:",max(marks))
print("Lowest marks:",min(marks))
print("Average marks:",sum(marks)/5)

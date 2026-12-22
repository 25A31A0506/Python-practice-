#Remove all duplicate characters from a string, keeping only the first occurrence.
n=input("Enter the string:")
printed=[]
removed=""
for i in range(len(n)):
    if n[i] not in printed:
        removed+=n[i]
    printed.append(n[i])
print("After removing duplicates:",removed)

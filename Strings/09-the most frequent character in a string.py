#Find the most frequent character in a string.
n=input("Enter the string:")
longest=0
value=n[0]
for i in range(len(n)):
    current=0
    for j in range(len(n)):
        if n[i]==n[j]:
            current+=1
    if current>longest:
        longest=current
        value=n[i]      
print(value)

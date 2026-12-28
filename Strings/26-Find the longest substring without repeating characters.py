#Find the longest substring without repeating characters.
n=input("Enter the string:")        
longest=""       
for i in range(len(n)):
    current=""
    for j in range(i,len(n)):
        if n[j] in current:
            break
        current+=n[j]
        if len(current)>len(longest):
            longest=current
print(longest)

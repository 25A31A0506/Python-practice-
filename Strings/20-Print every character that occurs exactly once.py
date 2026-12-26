#Print every character that occurs exactly once.
n=input("Enter the string:") 
result=""         
for i in range(len(n)):
    count=0
    for j in range(len(n)):
        if n[i]==n[j]:
            count+=1
    if count==1:
        result+=n[i]
print(result)

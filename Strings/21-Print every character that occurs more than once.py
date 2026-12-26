#Print every character that occurs more than once, without printing duplicates.
n=input("Enter the string:") 
result=""         
for i in range(len(n)):
    count=0
    if n[i] not in result:
        for j in range(len(n)):
            if n[i]==n[j]:
                count+=1
        if count>1:
            result+=n[i]
print(result)

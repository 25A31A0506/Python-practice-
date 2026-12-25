#Remove all spaces from a string.
n=input("Enter the string:") 
result=""         
for i in n:
    if i!=" ":
        result+=i
print(result)

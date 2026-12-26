#Remove all vowels from a string.
n=input("Enter the string:") 
result=""         
for i in n:
    if i not in"aeiouAEIOU":
        result+=i
print(result)

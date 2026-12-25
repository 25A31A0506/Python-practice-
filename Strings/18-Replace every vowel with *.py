#Replace every vowel with *.
n=input("Enter the string:") 
result=""         
for i in n:
    if i in"aeiouAEIOU":
        result+="*"
    else:
        result+=i
print(result)

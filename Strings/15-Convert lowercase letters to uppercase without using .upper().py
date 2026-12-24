#Convert lowercase letters to uppercase without using .upper().
n=input("Enter the string:")  
result=""
for i in n:
    if i.islower():
        result+=chr(ord(i)-32)
    else:
        result+=i      
print(result)

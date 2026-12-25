#Convert uppercase letters to lowercase without using .lower().
n=input("Enter the string:") 
result="" 
for i in n:
    if i.isupper():
        result+=chr(ord(i)+32)
    else:
        result+=i
print(result)

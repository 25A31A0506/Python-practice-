#count the number of uppercase and lowercase letters.
n=input("Enter the string:")   
count1=0
count2=0  
for i in n:
    if i.isupper():
        count1+=1
    elif i.islower():
        count2+=1
print("No.of uppercase is:",count1)   
print("No.of lowercase is:",count2)

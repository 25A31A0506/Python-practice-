#Count the number of digits, alphabets, spaces, and special characters in a string.
n=input("Enter the string:")   
count1=0
count2=0 
count3=0
count4=0 
for i in n:
    if i.isdigit():
        count1+=1
    elif i.isalpha():
        count2+=1
    elif i.isspace():
        count3+=1
    else:
        count4+=1     
print("No.of digits is:",count1) 
print("No.of alphabets is:",count2)   
print("No.of space is:",count3)   
print("No.of special charecters is:",count4)

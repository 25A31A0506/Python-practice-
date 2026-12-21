#Find the first non-repeating character in a string.
n=input("Enter the string:")
for i in n:
    count=0
    for j in n:
        if i==j:
            count+=1
    if count==1:
        print(i)     
        break

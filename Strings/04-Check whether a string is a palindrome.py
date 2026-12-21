#Check whether a string is a palindrome.
n=input("Enter the string:")
reverse=""
for i in range(len(n)-1,-1,-1):
    reverse+=n[i]
if reverse==n:
    print("Palindrome")  
else:
    print("Not a palindrome")

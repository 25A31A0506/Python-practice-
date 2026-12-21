#Reverse a string without using [::-1] or reversed().
n=input("Enter the string:")
reverse=""
for i in range(len(n)-1,-1,-1):
    reverse+=n[i]
print(reverse)

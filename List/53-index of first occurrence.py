#Find the index of the first occurrence of a given element without using index().
n=int(input("Size is:"))
number=list(map(int,input().split()))
key=int(input("Enter the key"))
for i in range(n):
    if number[i]==key:
        print("Required index is:",i)
        break 
else:
    print("key not find")

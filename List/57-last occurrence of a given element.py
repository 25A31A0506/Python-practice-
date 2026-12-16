#Find the last occurrence of a given element without using index().
n=int(input("Size is:"))
number=list(map(int,input().split()))
key=int(input("Enter the key:"))
occurence=0
for i in range(n):
    if number[i]==key:
        occurence=i
print("Last ouccurence is:",occurence)

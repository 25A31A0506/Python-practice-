#Find the longest sequence of the same value.
n=int(input("Size is:"))
number=list(map(int,input().split()))
current=1
highest=1
element=[number[0]]
for i in range(1,n):
    if number[i]==number[i-1]:
        current+=1
    else:
        current=1    
    if current>highest:
        highest=current
        element=[number[i]]  
print(element*highest)

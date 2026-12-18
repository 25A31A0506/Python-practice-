#Find the element that appears the least frequently.
n=int(input("Size is:"))
number=list(map(int,input().split()))
lowest=float('inf')
value=[]
for i in range(n):
    count=0
    for j in range(n):
        if number[i]==number[j]:
            count+=1
    if count<lowest:
        lowest=count
        value=[number[i]]
print(value)

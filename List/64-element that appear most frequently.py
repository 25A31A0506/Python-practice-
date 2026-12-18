#Find the element that appears the most frequently.
n=int(input("Size is:"))
number=list(map(int,input().split()))
highest=0
value=[]
for i in range(n):
    count=0
    for j in range(n):
        if number[i]==number[j]:
            count+=1
    if count>highest:
        highest=count
        value=[number[i]]
print(value)

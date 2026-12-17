#swap the first half and second half of a list..
n=int(input("Size is:"))
number=list(map(int,input().split()))
mid=n//2
first=[]
second=[]
for i in range(mid):
    first.append(number[i])
for i in range(mid,n):
    second.append(number[i])    
second.extend(first)    
print(second)

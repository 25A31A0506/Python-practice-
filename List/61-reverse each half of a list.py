#Reverse each half of a list.
n=int(input("Size is:"))
number=list(map(int,input().split()))
mid=n//2
first=[]
second=[]
for i in range(mid):
    first.append(number[i])
for i in range(mid,n):
    second.append(number[i])    
first_rev=list(reversed(first))
second_rev=list(reversed(second))
first_rev.extend(second_rev)
print(first_rev)

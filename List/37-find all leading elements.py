#Find all leaders in a list.
#A leader is an element that is greater than every element to its right.
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
leader=[]
for i in range(n):
    count=0
    for j in range(i+1,n):
        if number[i]<=number[j]:
            count+=1
    if count==0:
        leader.append(number[i])
print(leader)

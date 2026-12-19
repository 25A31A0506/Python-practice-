#Remove all elements that appear more than once.
n=int(input("Size is:"))
number=list(map(int,input().split()))
element=[]
for i in range(n):
    count=0
    for j in range(n):
        if number[i]==number[j]:
            count+=1
    if count==1:
        element.append(number[i])   
print(element)

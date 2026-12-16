#Find all elements greater than the average of the list.
n=int(input("Size is:"))
number=list(map(int,input().split()))
total=0
for i in range(n):
    total+=number[i]
average=total/n
element=[]
for i in range(n):
    if number[i]>average:
        element.append(number[i])
if len(element)>0:
    print(element)       
else:
    print("No such elements")

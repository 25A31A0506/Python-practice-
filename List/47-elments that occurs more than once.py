#Find all elements that occurse more than once.
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
duplicate=[]
count1=0
for i in range(n):
    count=0
    for j in range(n):
        if number[i]==number[j]:
            count+=1
    if count>1 and number[i] not in duplicate:
        duplicate.append(number[i])
        count1+=1
if count1>0:
    print("Elements are:")
    for num in duplicate:
        print(num)
else:
    print("No such element")

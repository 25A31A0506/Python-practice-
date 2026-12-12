#Find the sum of elements that appear exactly once.
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
element=[]
for i in range(n):
    count=0
    for j in range(n):
        if number[i]==number[j]:
            count+=1
    if count==1:
        element.append(number[i])
total=0
for num in element:
    total+=num
print("sum is:",total)

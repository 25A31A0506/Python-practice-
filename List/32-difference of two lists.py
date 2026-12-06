#Find the difference of two lists(elements present in list 1 but not in list2).
n=int(input("Size is:"))
list1=[]
print("Enter list1:")
for i in range(n):
    list1.append(int(input()))
list2=[]
print("Enter list2:")
for i in range(n):
    list2.append(int(input()))
difference=[]
for num1 in list1:
    count=0
    for num2 in list2:
        if num1==num2:
            count+=1
    if count==0:
        difference.append(num1)
print(difference)

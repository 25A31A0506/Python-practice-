#Find the union of two lists.
n=int(input("Size is:"))
list1=[]
print("Enter list2:")
for i in range(n):
    list1.append(int(input()))
list2=[]
print("Enter list1:")
for i in range(n):
    list2.append(int(input()))
union=[]
for num1 in list1:
    if num1  not in union:
        union.append(num1)
for num2 in list2:
    if num2 not in union:
        union.append(num2)
print(union)

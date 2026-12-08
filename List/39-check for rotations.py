#check whether two lists are rotations of each other.
n=int(input("Size is:"))
list1=[]
print("Enter list1:")
for i in range(n):
    list1.append(int(input()))
list2=[]
print("Enter list2:")
for i in range(n):
    list2.append(int(input()))
new_list=list1+list1
count=0
for i in range(n):
    if list2==new_list[i:i+n]:
        count+=1
if count==1:
    print("List is rotational")
else:
    print("List is not rotational")

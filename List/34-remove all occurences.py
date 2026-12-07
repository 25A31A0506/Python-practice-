#Remove all occurrences of a given element.
n=int(input("Size is:"))
key=int(input("Enter the key:"))
number=[]
for i in range(n):
    number.append(int(input()))
remain=[]
for num in number:
    if num!=key:
        remain.append(num)
print(remain)

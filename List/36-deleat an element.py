#Delete an element at a given position (without pop() or del).
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
position=int(input("Enter the position:"))
element=[]
for i in range(n):
    if i!=position:
        element.append(number[i])
print(element)

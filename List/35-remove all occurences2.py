#Remove all occurrences of a given element.
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
element=int(input("Enter the element:"))
position=int(input("Enter the position:"))
number.append(0)
for i in range(n,position,-1):
    number[i]=number[i-1]
number[position]=element
print("After insertion:")
print(number)

#Find the sum of all unique elements.
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
unique=[]
for i in range(n):
    if number[i] not in unique:
        unique.append(number[i])
total=0
for num in unique:
    total=total+num
print("Sum is",total)

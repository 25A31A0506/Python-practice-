#Find the element with lowest frequency.
n=int(input("Size is:"))
number=[]
min_count=float('inf')
min_element=None
for i in range(n):
    number.append(int(input()))
for i in range(n):
    count=0
    for j in range(n):
        if number[i]==number[j]:
            count=count+1
    if count<min_count:
        min_count=count
        min_element=number[i]
print("Lowest frequency element is:")
print(min_element)

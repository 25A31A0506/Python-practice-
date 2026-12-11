#Find the element with highest frequency.
n=int(input("Size is:"))
number=[]
max_count=0
max_element=None
for i in range(n):
    number.append(int(input()))
for i in range(n):
    count=0
    for j in range(n):
        if number[i]==number[j]:
            count=count+1
    if count>max_count:
        max_count=count
        max_element=number[i]
print("Highest frequency element is:")
print(max_element)

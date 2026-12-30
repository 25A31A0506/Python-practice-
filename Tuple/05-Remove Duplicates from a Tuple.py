#Remove Duplicates from a Tuple.
n=int(input("Size is:"))  
number=tuple(map(int,input().split()))
element=()   
for num in number:
    if num not in element:
        element+=(num,)
print(element)

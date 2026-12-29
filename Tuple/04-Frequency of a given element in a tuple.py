#Frequency of a given element in a tuple.
n=int(input("Size is:"))  
number=tuple(map(int,input().split()))
count=0
key=int(input("Enter the key element:"))
for num in number:
    if key==num:
        count+=1
print("frequency is:",key,"---->",count)

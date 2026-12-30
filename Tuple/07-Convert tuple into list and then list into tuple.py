#Convert tuple into list and then list into tuple.
n=int(input("Size is:"))  
number=tuple(map(int,input().split()))
element1=[]
for num in number:
        element1.append(num)
print("touple to list:",element1)    
element1.append(10)   
element1.pop(0)
element2=()
for num in element1:
    element2+=(num,)
print("list to tuple:",element2)

#Move all zeros to the beginning while maintaining the order of the other elements.
n=int(input("Size is:"))
number=list(map(int,input().split()))
zero=[]
element=[]
for i in range(n):
    if number[i]==0:
        zero.append(number[i])
    else:
        element.append(number[i])    
zero.extend(element) 
print(zero)

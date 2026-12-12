#Move the all zeros to the end while maintaining the order of other elements.
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
total=[]
element=[]
zero=[]
for num in number:
        if num!=0:
            element.append(num)
        elif num==0:
            zero.append(num)
element.extend(zero)
print(element)

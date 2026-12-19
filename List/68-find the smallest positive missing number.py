#Find the smallest positive missing number.
n=int(input("Size is:"))
number=list(map(int,input().split()))
element=set(number)
i=1
while i in element:
    i+=1
print(i)

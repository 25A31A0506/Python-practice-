#Find the third smallest element in a list.
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
FS=float('inf')
SS=float('inf')
TS=float('inf')
for i in range(n):
    if number[i]<FS:
        TS=SS
        SS=FS
        FS=number[i]
    elif number[i]<SS:
        TS=SS
        SS=number[i]
    elif number[i]<TS:
        TS=number[i]
if TS==float('inf'):
    print("No third smallest element")
else:
    print("Third smallest is:",TS)

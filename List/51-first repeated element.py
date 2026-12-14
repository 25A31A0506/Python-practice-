#Find the first repeating element in the list.
n=int(input("Size is:"))
number=list(map(int,input().split()))
for i in range(n):
    for j in range(i+1,n):
        if number[i]==number[j]:
            print(number[i])
            break
    else:
        continue
    break

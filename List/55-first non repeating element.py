#Find the first non repeating element in the list.
n=int(input("Size is:"))
number=list(map(int,input().split()))
for i in range(n):
    count=0
    for j in range(n):
        if number[i]==number[j]:
            count+=1
    if count==1:
        print(number[i])
        break
else:
    print("No non-repeating elements")

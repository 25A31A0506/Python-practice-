#Find the majority element(appears more than n//2 times).
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
for i in range(n):
    count=0
    for j in range(i,n):
        if number[i]==number[j]:
            count+=1
    if count>n//2:
        print("majority element is:")
        print(number[i])
        break
else:
    print("No majority element:")

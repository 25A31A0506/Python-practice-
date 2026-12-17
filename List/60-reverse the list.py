#Reverse the list without using reverse().
n=int(input("Size is:"))
number=list(map(int,input().split()))
reverse=[]
for i in range(n-1,-1,-1):
    reverse.append(number[i])
print(reverse)

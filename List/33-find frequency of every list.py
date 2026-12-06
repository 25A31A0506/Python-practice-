#Find the frequency of every element in a list.
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
printed=[]
for i in range(n):
    if number[i] not in printed:
        count=0
        for j in range(n):
            if number[i]==number[j]:
                count+=1
        print(number[i],"--->",count)
        printed.append(number[i])

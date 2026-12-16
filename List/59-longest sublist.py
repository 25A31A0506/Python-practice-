#Find the longest sublist of consecutive decreasing elements
n=int(input("Size is:"))
number=list(map(int,input().split()))
current=1
smallest=1
current_list=[number[0]]
smallest_list=[number[0]]
for i in range(1,n):
    if number[i]<number[i-1]:
        current+=1
        current_list.append(number[i])
    else:
        current=1
        current_list=[number[i]]    
    if current>smallest:
        smallest=current
        smallest_list=current_list.copy()
print(smallest_list)

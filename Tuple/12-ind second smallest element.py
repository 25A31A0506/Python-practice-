#Find second smallest element.
print("Enter the tuple:")
n=tuple(map(int,input().split()))
element=()
smallest=float('inf')
sec_smallest=float('inf')
for num in n:
    if num not in element:
        element+=(num,)
for i in range(len(element)):
    if element[i]<smallest:
        sec_smallest=smallest
        smallest=element[i]
    if element[i]<sec_smallest and element[i]>smallest:
        sec_smallest=element[i]  
if sec_smallest==float('inf'):         
    print("No such element") 
else:
    print(sec_smallest)

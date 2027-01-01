#Find second largest element.
print("Enter the tuple:")
n=tuple(map(int,input().split()))
element=()
largest=float('-inf')
sec_largest=float('-inf')
for num in n:
    if num not in element:
        element+=(num,)
for i in range(len(element)):
    if element[i]>largest:
        sec_largest=largest
        largest=element[i]
    if element[i]>sec_largest and element[i]<largest:
        sec_largest=element[i]   
print(sec_largest)

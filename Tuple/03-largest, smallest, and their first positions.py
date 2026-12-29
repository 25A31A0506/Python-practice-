#largest, smallest, and their first positions.
n=int(input("Size is:"))  
number=tuple(map(int,input().split()))
largest=number[0]
smallest=number[0]
largest_value=0
smallest_value=0
for i in range(len(number)):
    if number[i]>largest:
        largest=number[i]
        largest_value=i
    elif number[i]<smallest:
        smallest=number[i] 
        smallest_value=i
print("largest:",largest)      
print("smallest:",smallest)   
print("largest index:",largest_value)  
print("smallest index:",smallest_value)

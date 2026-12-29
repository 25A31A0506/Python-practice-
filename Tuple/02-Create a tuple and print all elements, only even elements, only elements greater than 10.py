#Create a tuple and print all elements, only even elements, only elements greater than 10.
n=int(input("Size is:"))  
number=tuple(map(int,input().split()))
print("All elements are:")
for i in range(n):
    print(number[i])
print("Even elements are:")    
for i in range(n):
    if number[i]%2==0:
        print(number[i])
print("Elements greater than 10:")        
for i in range(n):       
    if number[i]>10:
        print(number[i])

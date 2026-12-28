#Create a tuple of 8 integers and print:first element, last element, middle elements, length of the tuple.
n=int(input("Size is:"))  
number=tuple(map(int,input().split()))
length=len(number)
print("First element:",number[0])
print("Last element is:",number[length-1])
if length%2==0:
     print("Middle element is:",number[length//2-1],",",number[length//2])
else:
    print("Middle element is:",number[length//2])     
print("Length is",length)

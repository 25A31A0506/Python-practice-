#Reverse a tuple without using [::-1] or reversed().
n=int(input("Size is:"))  
number=tuple(map(int,input().split()))
element=()   
for i in range(len(number)-1,-1,-1):
        element+=(number[i],)
print(element)

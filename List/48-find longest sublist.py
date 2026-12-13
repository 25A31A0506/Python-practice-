#Find the longest sublist whose elements have the same value.
n=int(input("size is:"))
number=[]
current=1
longest=1
final=[]
for i in range(n):
    number.append(int(input()))
value=number[0]
for i in range(1,n):
    if number[i]==number[i-1]:
        current+=1
    else:
        current=1
    if current>longest:
        longest=current
        value=number[i]
final.append(value)
print("longest sublist:",final*longest)

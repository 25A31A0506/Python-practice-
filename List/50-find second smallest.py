#Find the second smallest distinct element in a list.
n=int(input("Size is:"))
number=list(map(int,input().split()))
sma=float('inf')
sec_sma=float('inf')
duplicate=[]
for i in range(n):
    if number[i] not in duplicate:
        duplicate.append(number[i])
for num in duplicate:
    if num<sma:
        sec_sma=sma
        sma=num
    elif num<sec_sma and num>sma:
        sec_sma=num
print("Second smallest is:",sec_sma)

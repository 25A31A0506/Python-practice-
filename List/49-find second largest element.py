#Find the second largest distinct element in a list.
n=int(input("Size is:"))
number=list(map(int,input().split()))
duplicate=[]
lar=float('-inf')
sec_lar=float('-inf')
for i in range(n):
    if number[i] not in duplicate:
        duplicate.append(number[i])
for num in duplicate:
    if num>lar:
        sec_lar=lar
        lar=num
    elif num>sec_lar and num<lar:
        sec_lar=num
print("Second largest is:",sec_lar)

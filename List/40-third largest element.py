#Find the third largest element in a list.
n=int(input("Size is:"))
number=[]
for i in range(n):
    number.append(int(input()))
FH=float('-inf')
SH=float('-inf')
TH=float('-inf')
for i in range(n):
    if number[i]>FH:
        TH=SH
        SH=FH
        FH=number[i]
    elif number[i]>SH and number[i]<FH:
        TH=SH
        SH=number[i]
    elif number[i]>TH and number[i]<SH:
        TH=number[i]
print("Third highest is:",TH)

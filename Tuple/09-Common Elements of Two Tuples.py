#Common Elements of Two Tuples.
print("Enter first tuple:")
number1=tuple(map(int,input().split()))
print("Enter 2nd tuple:")
number2=tuple(map(int,input().split()))
element=()
for num1 in number1:
    for num2 in number2:
        if num1==num2 and num1 not in element:
            element+=(num1,)
print(element)

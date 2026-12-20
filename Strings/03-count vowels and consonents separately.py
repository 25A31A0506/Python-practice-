#count vowels and consonents separately.
n=input("Enter the string:")
count1=0
count2=0
for char in n:
    if char in "aeiouAEIOU":
        count1+=1
    elif char.isalpha():
        count2+=1    
print("vowels:",count1)       
print("consonents:",count2)

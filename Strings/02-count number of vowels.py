#Count the number of vowels in a string.
n=input("Enter the string:")
count=0
for char in n:
    if char in "aeiouAEIOU":
        count+=1
print(count)

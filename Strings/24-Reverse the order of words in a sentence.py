#Reverse the order of words in a sentence.
n=input("Enter the string:")        
words=n.split()
result=""
for i in range(len(words)-1,-1,-1):
    result+=words[i]+" "
print(result)

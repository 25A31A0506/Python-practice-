#Find the longest and shortest word.
n=input("Enter the string:")        
words=n.split()
longest=words[0]
shortest=words[0]
for word in words:
    if len(word)>len(longest):
        longest=word
    if len(word)<len(shortest):
        shortest=word
print("Longest is:",longest)     
print("Shortest is:",shortest)

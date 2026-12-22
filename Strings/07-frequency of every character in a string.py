#Find the frequency of every character in a string.
n=input("Enter the string:")
printed=[]
for i in range(len(n)):
    if n[i] not in printed:
        count=0
        for j in range(len(n)):
            if n[i]==n[j]:
                count+=1
        print(n[i],"--->",count)
        printed.append(n[i])

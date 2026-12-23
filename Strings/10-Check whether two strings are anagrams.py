#Check whether two strings are anagrams.
n1=input("Enter the 1st string:")
n2=input("Enter the 2nd string:")     
if len(n1)!=len(n2):
    print("Not an anagram")
else:
    for i in range(len(n1)):
        count1=0
        count2=0
        for j in range(len(n1)):
            if n1[i]==n1[j]:
                count1+=1
        for j in range(len(n2)): 
            if n1[i]==n2[j]:
                count2+=1  
        if count1!=count2:
            print("Not an anagram")
            break
    else:
        print("Anagram")

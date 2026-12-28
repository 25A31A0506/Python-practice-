#Check whether one string is a substring of another without using in.
n1=input("Enter the 1st string:")        
n2=input("Enter the 2nd string:")
if len(n1)>len(n2):
    for i in range(len(n1)-len(n2)+1):
        if n1[i:i+len(n2)]==n2:
            print("Substring")
            break
    else:
        print("Not a substring")            
else:
    for i in range(len(n2)-len(n1)+1):
        if n2[i:i+len(n1)]==n1:
            print("Substring")
            break
    else:
        print("Not a substring")

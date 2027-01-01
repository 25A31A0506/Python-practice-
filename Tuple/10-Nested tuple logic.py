#Nested tuple logic.
students=(("Ravi",85),("Anu",92),("Kiran",78),("priya",92),("john",88))   
highest=students[0][1]
for student in students:
    if student[1]>highest:
        highest=student[1]
print("Highest marks:",highest)  
print("Students with highest marks:")   
for student in students:
    if student[1]==highest:
        print(student[0])   
total=0
for student in students:
    total+=student[1]    
average=total/len(students)    
print("Average is:",average)   
print("Students who secure above 85:")
for student in students:
    if student[1]>85:
        print(student[0])

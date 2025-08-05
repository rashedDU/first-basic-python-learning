
subject_name = input("Enter Subject Name: ")
obtained_marks = int(input("Enter obtained Marks: "))

grade = " "
gpa = 0.0

valid = True

# while valid:

if obtained_marks > 100:
    print('input invalid')
    valid = False
elif obtained_marks >= 80:
    grade = "A+"
    gpa = 5.0

elif obtained_marks >= 70:
    grade = "A"
    gpa = 4.0

elif obtained_marks >= 60:
    grade = "A-"
    gpa = 3.0

elif obtained_marks >= 50:
    grade = "B+"
    gpa = 2.0

elif obtained_marks >= 33:
    grade = "B"
    gpa = 1.0

else:
    print('invalid')
    valid = False
    
if valid:
    print(f'Subject Name: {subject_name}')
    print(f'Grade Point: {grade}')
    print(f'Obtained GPA: {gpa}') 

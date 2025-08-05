#nested..if...else
attendence = int(input("Attendance: "))
grade = float(input("Grade: "))

if attendence >= 90:
    if grade >= 3.75:
        print("Got 100 % Scholership....")
    elif grade >= 3.0:
        print("Got 50 % Scholership....")
    else:
        print(" You Looser...")

elif attendence >= 70:
    if grade >= 3.5:
        print("Got 50 % Scholership")
    elif grade >= 3.0:
        print("Got20 % Scholership.....")
    else: 
        print(" You looser....")
    
else:
    print("You loser.....")
    

student_name=input("ENTER THE STUDENTS NAME:")
subject1=float(input("enter the marks in subject1: "))
subject2=float(input("enter the marks in subject2: "))
subject3=float(input("enter the marks in subject3: "))
subject4=float(input("enter the marks in subject4: "))
subject5=float(input("enter the marks in subject5: "))
total=subject1+subject2+subject3+subject4+subject5
percentage=(total/500)*100
if subject1 < 35 or subject2 < 35 or subject3 < 35 or subject4 < 35 or subject5 < 35:
    print("FAIL")
else: 
    if percentage >= 90:
        print("Grade A")
    elif percentage >= 80:
        print("Grade B")
    elif percentage >= 70:
        print("Grade C")
    elif percentage >= 60:
        print("Grade D")
    else:
        print("Grade E")
print("Student Name:", student_name)
print("Total Marks:", total)
print("Percentage:", percentage, "%")
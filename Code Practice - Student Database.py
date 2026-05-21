def calculate_grade(score):
    if score >= 80:
        boundary = "A"
    elif score >= 70:
        boundary = "B"
    elif score >= 60:
        boundary= "C"
    else:
        boundary = "D"
    return boundary

def opt_1():
    for i in range(len(students)):
        grade = calculate_grade(scores[i])
        print("\n",students[i],"-",scores[i],"-",grade,"\n")

def opt_2():
    new_name = str(input("\n Enter the new students name:"))
    students.append(new_name)
    add_score = int(input("What score did they get in number form?:"))
    scores.append(add_score)

def opt_3():
    found = 0
    del_student = str(input("\n Enter the name of the student you want to delete:"))
    for i in range(len(students)):
        if students[i] == del_student:
            found = 1
    if found == 1:
        index = students.index(del_student)
        students.pop(index)
        scores.pop(index)
    else:
        print("Student not found")

def opt_4():
    max_mark = 0
    for i in range(len(students)):
        if scores[i] > max_mark:
            max_mark = scores[i]
            max_student = students[i]
    print("\n The student with the highest score of",max_mark,"out of 100 is",max_student, "\n")

def opt_5():
    score_total = 0
    for i in range(len(students)):
        score_total = score_total + scores[i]
    average = score_total / len(students)
    print("\n The Average is",average, "\n")

def opt_6():
    with open("data.txt","a") as file:
        for i in range(len(students)):
            grade = calculate_grade(scores[i])
            student = students[i]
            score = str(scores[i])
            record = student + " " + score + " " + grade + "\n"
            file.write(record)


#Main Code
max_student = " "
students = ["Luffy","Senku","Asta","Thorfinn","Rimuru"]
scores = [30,100,50,67,60]

while True:
    Menu = input("Enter a number in integer form: \n"
                    "1. Show all students \n"
                    "2. Add a student \n"
                    "3. Remove a student \n"
                    "4. Show highest scorer \n"
                    "5. Show average score \n"
                    "6. Save to file \n"
                    "7. Exit \n")
    
    if Menu == "1":
        opt_1()
    elif Menu == "2":
        opt_2()
    elif Menu == "3":
        opt_3()
    elif Menu == "4":
        opt_4()
    elif Menu == "5":
        opt_5()
    elif Menu == "6":
        opt_6()
    elif Menu == "7":
        break
    else: print("Invalid input. Please enter a number.")
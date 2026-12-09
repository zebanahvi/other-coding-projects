"""
AP Computer Science Principles - Performance Task
The for loops and if/else statements from two of the program's functions, logGrades() and convertNumGrades(),
were reused from an Introduction to Python: Semester 1 Project that I made in 2024.

For this Create Task I have made several improvements upon my original code, including:

    - Creating 2D Lists that distinguish between regular, honors, and AP courses
    - Calculating both weighted and unweighted GPA
    - Organizing steps of the program into functions, some containing arguments
    - Printing 2-column transcripts that print the class names along with the grade type of choice.

"""

# 2D LISTS

classes = [
    [], # non-AP classes
    [], # Honors classes
    []  # AP classes   <---- The rest of the 2D lists follow the same format.
]
num_grades = [
    [],
    [],
    []
]
letter_grades = [
    [],
    [],
    []
]
grade_points = [
    [],
    [],
    []
]

# FUNCTION DEFINITIONS
def getClasses(): # Sequencing in the procedure
    for i in range(1, num_classes + 1): # Iteration
        course = input(f'Class {i}: ')
        if "AP" in course: # Selection
            classes[2].append(course)
        elif "Honors" in course:
            classes[1].append(course)
        else:
            classes[0].append(course)
    print("Courses: ")
    for type in classes:
        for course in type:
            print(f'- {course}')

def logGrades():
    i = 0
    print("\nInput your grades for each subject: ")
    for row in classes:
        for subject in row:
            score = float(input(f'{subject}: ').strip())
            try:
                # Converting variables (string to float)
                num_grades[i].append(score)
            except ValueError:
                print("Invalid input. Please enter a grade percentage.")
        i += 1
    return num_grades

def convertNumGrades():
    i = 0
    for list in num_grades:
        for score in list:
            if score >= 89.5:
                letter_grades[i].append("A")
                grade_points[i].append(4.0)
            elif score >= 79.5:
                letter_grades[i].append("B")
                grade_points[i].append(3.0)
            elif score >= 69.5:
                letter_grades[i].append("C")
                grade_points[i].append(2.0)
            elif score >= 59.5:
                letter_grades[i].append("D")
                grade_points[i].append(1.0)
            else:
                letter_grades[i].append("F")
                grade_points[i].append(0.0)
        i += 1

def calc_unweighted_GPA():
    grade_point_sum = 0
    for list in grade_points:
        for item in list:
            grade_point_sum += item
    unweighted_GPA = grade_point_sum/ num_classes
    unweighted_GPA = round(unweighted_GPA, 1)
    return unweighted_GPA

def calc_weighted_GPA():
    grade_point_sum = 0
    i = 0
    for list in weighted_grade_points:
        j = 0
        for item in list:
            if i == 1:
                weighted_grade_points[i][j] += 0.5
            elif i == 2:
                weighted_grade_points[i][j] += 1.0
            grade_point_sum += weighted_grade_points[i][j]
            j += 1
        i += 1
    weighted_gpa = grade_point_sum / num_classes
    weighted_gpa = round(weighted_gpa, 1)
    return weighted_gpa

def printTranscript(column1, column2): # arguments
    print("-------------------------")
    if column2 == weighted_grade_points:
        x = "weighted grade points"
    elif column2 == grade_points:
        x = "unweighted grade points"
    elif column2 == letter_grades:
        x = "letter grades"
    elif column2 == num_grades:
        x = "percentage grades"
    print(f'Transcript (displaying individual {x}):')
    for i in range(len(column1)):
        for j in range(len(column1[i])):
            print(f'{column1[i][j]}: {column2[i][j]}')
    print("-------------------------\n")



# OPENING

print("\n --------------------------- GPA Calculator ----------------------------")
print(" --> Calculates both unweighted and weighted GPA for AP/Honors Students.\n")

# MAIN - EXECUTION OF FUNCTIONS

num_classes = int(input("How many classes are you taking? ")) # User inputs # of classes enrolled in

getClasses() # Prints the classes you are taking
logGrades() # User inputs grades (percentage format)

convertNumGrades() # Converts the scores to unweighted grade point form and letter grade form
weighted_grade_points = grade_points.copy() # Duplicates the grade point list to use a separate list for weighted GPA calculation

# Prints unweighted GPA
print(f'Unweighted GPA: {calc_unweighted_GPA()}')

# Prints weighted GPA
print(f'Weighted GPA: {calc_weighted_GPA()}')

# Customize what kind of 2-column transcript should be printed, based on arguments

printTranscript(classes, letter_grades)

"""
printTranscript(classes, num_grades)
printTranscript(classes, grade_points)
printTranscript(classes, weighted_grade_points)
"""


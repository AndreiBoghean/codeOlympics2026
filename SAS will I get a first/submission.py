thirdYear = input().split(": ")[1].split(", ")

fourthYear_raw = input()
if ", " in fourthYear_raw:
    fourthYear = fourthYear_raw.split(": ")[1].split(", ")
else:
    fourthYear = []

gradeToPoint = {
    "A1": 22,    
    "A2": 21,    
    "A3": 20,    
    "A4": 19,    
    "A5": 18,    
    "B1": 17,    
    "B2": 16,    
    "B3": 15,    
    "C1": 14,    
    "C2": 13,    
    "C3": 12,    
    "D1": 11,    
    "D2": 10,    
    "D3": 9,    
    "E1": 8,    
    "E2": 7,    
    "E3": 6,    
    "F1": 5,    
    "F2": 4,    
    "F3": 3,    
    "G1": 2,    
    "G2": 1,    
    "H": 0   
}

def rnd(x):
    return x
    return round(x, 1)

pointToGrade = {val: key for key, val in gradeToPoint.items()}
    
thirdYearGPA = 0.4*sum([gradeToPoint[grade] for grade in thirdYear])/12.0
fourthYearGPA = 0.6*sum([gradeToPoint[grade] for grade in fourthYear])/12.0

total_As = len([x for x in thirdYear+fourthYear if "A" in x])

if len(fourthYear) == 12:
    gpa = thirdYearGPA + fourthYearGPA
    if gpa >= 17.45: print(True)
    elif gpa >= 17.05 and total_As >= 12: print(True)
    else: print(False)
else:
    remaining_grades = 12 - len(fourthYear)
    
    # gr = "B1"
    # final_gpa = thirdYearGPA + fourthYearGPA + remaining_grades * 0.6 * gradeToPoint[gr]*10/120
    # print(final_gpa)
    
    def missing_points(grade_score):
        final_gpa = grade_score
        return (final_gpa - (thirdYearGPA + fourthYearGPA)) * 120 / (remaining_grades * 0.6 * 10)
    
    grade_points = missing_points(17.45)
    # print(f"gradepoints {grade_points=}")
    
    # conditions: gpa >= 17.5 or gpa >= 17.1 and As >= 12
    
    if total_As < 12: needed_points = rnd(missing_points(17.45))
    else: needed_points = rnd(missing_points(17.05))
    
    if total_As == 11:
        needed_points = min(gradeToPoint["A5"], needed_points)
        
    
    
    if needed_points > 22.0:
        print(False)
    else:
        print(pointToGrade[round(needed_points)])

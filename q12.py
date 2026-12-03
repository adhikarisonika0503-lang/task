age = int(input("Enter your age: "))
gender = input("Enter your gender (M/F): ").upper()
days = int(input("Enter number of working days: "))
if age >= 18 and age < 30:
    if gender == 'M':
        wage = 700
    elif gender == 'F':
        wage = 750
    else:
        wage = 0
elif age >= 30 and age <= 40:
    if gender == 'M':
        wage = 800
    elif gender == 'F':
        wage = 850
    else:
        wage = 0
else:
    wage = 0
if wage > 0:
    total = wage * days
    print("Total wage is Rs.", total)
else:
    print("Invalid age or gender")
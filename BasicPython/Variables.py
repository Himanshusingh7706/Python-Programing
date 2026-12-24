'''meal_total = 185 # it is called assgment 
tip = 15
grand_total = meal_total + tip
print(grand_total) '''

# i have to write the program like that is mention in the book
print('Welcome to the Gpa calculator')
print('Please enter all you later per grades , one per line')
print('Enter the blank line to designate the end')
# map from latter grade to point value 
points = {'A+' : 4.0 , 'A' : 4.0 , 'A-' : 3.67, 'B+' : 3.33 , 'B' : 3.0 , 'B-' : 2.67 , 'C+' : 2.33 , 'C' : 2.0 , 'C-' : 1.67 , 'D+' : 1.33, 'D' : 1.0, 'D-' : 0.67 , 'F+' : 0.33 ,'F' : 0.00 }
num_courses = 0
total_point = 0
done = False

while not done:
    grade = input()
    if grade == '':
        done = True
    elif grade not in points:
        print("Unknown grade '{0}'being ignored". format(grade))
    else:
        num_courses += 1
        total_point += points(grade)
if num_courses > 0:
    print('Your GPA is {0:.3} ' .format(total_point/num_courses))

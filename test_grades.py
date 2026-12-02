# This file is used to test the grades.py functions.
# It will run the functions and print the results to the console.

import grades

# Test calculate_average function
grades_list = [85, 90, 78, 92, 88]
average = grades.calculate_average(grades_list)
print(f"Average Grade: {average}")

# Test get_highest_grade function
highest_grade = grades.get_highest_grade(grades_list)
print(f"Highest Grade: {highest_grade}")

# Test is_valid_grade function
grades_list = [85, 90, 78, 92, 88, 101]
for grade in grades_list:
    print(f"Grade {grade}: {'Valid' if grades.is_valid_grade(grade) else 'Invalid'}")

# Test get_status function
grades_list = [85, 90, 78, 92, 88, 59]
for grade in grades_list:
    print(f"Grade {grade}: {grades.get_status(grade)}")

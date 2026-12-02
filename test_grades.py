import pytest
import grades

# Test calculate_average function
def test_calculate_average():
    grades_list = [85, 90, 78, 92, 88]
    assert grades.calculate_average(grades_list) == 88.4

    grades_list = [100, 0, 50]
    assert grades.calculate_average(grades_list) == 66.66666666666666

    grades_list = []
    assert grades.calculate_average(grades_list) == 0

    grades_list = [75]
    assert grades.calculate_average(grades_list) == 75

# Test get_highest_grade function
def test_get_highest_grade():
    grades_list = [85, 90, 78, 92, 88]
    assert grades.get_highest_grade(grades_list) == 92

    grades_list = [100, 0, 50]
    assert grades.get_highest_grade(grades_list) == 100

    grades_list = []
    assert grades.get_highest_grade(grades_list) == 0

    grades_list = [75]
    assert grades.get_highest_grade(grades_list) == 75

# Test is_valid_grade function
def test_is_valid_grade():
    assert grades.is_valid_grade(100) == True
    assert grades.is_valid_grade(0) == True
    assert grades.is_valid_grade(50) == True
    assert grades.is_valid_grade(-1) == False
    assert grades.is_valid_grade(101) == False

# Test get_status function
def test_get_status():
    assert grades.get_status(85) == "Passed"
    assert grades.get_status(60) == "Passed"
    assert grades.get_status(59) == "Failed"
    assert grades.get_status(0) == "Failed"
    assert grades.get_status(100) == "Passed"

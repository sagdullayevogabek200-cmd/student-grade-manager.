import grades


def test_calculate_average():
    grades_list = [85, 90, 78, 92, 88]
    assert grades.calculate_average(grades_list) == 86.6


def test_get_highest_grade():
    grades_list = [85, 90, 78, 92, 88]
    assert grades.get_highest_grade(grades_list) == 92


def test_is_valid_grade():
    assert grades.is_valid_grade(85) is True
    assert grades.is_valid_grade(0) is True
    assert grades.is_valid_grade(100) is True
    assert grades.is_valid_grade(-5) is False
    assert grades.is_valid_grade(105) is False


def test_get_status():
    assert grades.get_status(85) == "Passed"
    assert grades.get_status(60) == "Passed"
    assert grades.get_status(59) == "Failed"
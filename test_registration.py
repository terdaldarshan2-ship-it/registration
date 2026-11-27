from registration import calculate_fee


def test_student():
    assert calculate_fee("student", 3) == 300


def test_faculty():
    assert calculate_fee("faculty", 2) == 400


def test_industry():
    assert calculate_fee("industry", 2) == 1000from registration import calculate_fee


def test_student():
    assert calculate_fee("student", 3) == 300


def test_faculty():
    assert calculate_fee("faculty", 2) == 400


def test_industry():
    assert calculate_fee("industry", 2) == 1000
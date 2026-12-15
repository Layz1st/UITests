def test_say_hello():
    print("hello")


#Равенство:
def test_equal():
    assert 1 == 1

#Неравенство:


def test_not_equal():
    assert 1 != 2


#Проверка вхождения элемента:

def test_in_list():
    assert 3 in [1, 2, 1, 4]

#Проверка булевого значения:
def test_boolean():
    is_authenticated = True
    assert is_authenticated

#Проверка исключений:
import pytest
def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        1 / 0

#проверка сравнений
def test_lists():
    assert [1, 2, 3] == [1, 2, 4]
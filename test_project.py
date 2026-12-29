from datetime import datetime
import pytest 
from project import (convert_num,normalize_operator,parse_number,perform_calculation,tell_time,tell_date)

def test_parse_number():
    assert parse_number("five")==5
    assert parse_number("13")==13
    assert parse_number("5.5")==5.5
    assert parse_number("-3")==-3

def test_parse_invalid_number():
    with pytest.raises(ValueError):
        parse_number("hello")
    with pytest.raises(ValueError):
        parse_number("")
    with pytest.raises(ValueError):
        parse_number("invalid")

def test_normalize():
    assert normalize_operator("plus")=="+"
    assert normalize_operator("minus")=="-"
    assert normalize_operator("multiplied by")=="*"
    assert normalize_operator("divided by")=="/"
    assert normalize_operator("+")=="+"

def test_calculation():
    assert perform_calculation(10,"+",5) == 15
    assert perform_calculation(10,"-",2) == 8
    assert perform_calculation(10,"*",5) == 50
    assert perform_calculation(10,"/",5) == 2


def test_Calculation_error():
   assert perform_calculation(10, "/", 0) == (
   "Error: Division by zero is not allowed.")
   assert perform_calculation(10, "%", 5) == "Error: Invalid operator."

def test_Convert_num():
    assert convert_num("one") == 1
    assert convert_num("5") == 5
    assert convert_num("eleven") is None

def test_tell_time():
    
    result = tell_time()

    # Verify the returned time follows the 12-hour format with AM/PM.
    parsed_time = datetime.strptime(result, "%I:%M %p")
    assert parsed_time.strftime("%I:%M %p") == result


def test_tell_date():

    result = tell_date()

    # Verify the returned date follows the YYYY-MM-DD format.

    parsed_date = datetime.strptime(result, "%Y-%m-%d")
    assert parsed_date.strftime("%Y-%m-%d") == result
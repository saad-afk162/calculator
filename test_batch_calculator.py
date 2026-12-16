from batch_calculator import process_calculation

def test_batch_addition():

    assert process_calculation("add", "5", "4") == ("OK", 9, "")

def test_batch_subtraction():

    assert process_calculation("subtract", "6", "2") == ("OK", 4, "")

def test_division_by_zero():

    assert process_calculation("divide", "7", "0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_negative_numbers():

    assert process_calculation("add", "-5", "3") == ("OK", -2, "")

def test_decimal_numbers():

    assert process_calculation("add", "2.5", "1.5") == ("OK", 4, "")

def test_whitespace():

    assert process_calculation(" add ", " 4 ", " 2 ") == ("OK", 6, "")

def test_unknown_operation():

    assert process_calculation("power", "3", "4") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number():

    assert process_calculation("add", "xyz", "3") == ("ERROR", "", "INVALID_NUMBER")

def test_empty_operand():

    assert process_calculation("add", "", "6") == ("ERROR", "", "INVALID_NUMBER")

def test_unknown_operation_priority():

    assert process_calculation("power", "xyz", "0") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number_priority():

    assert process_calculation("divide", "xyz", "0") == ("ERROR", "", "INVALID_NUMBER")

def test_batch_division():

    assert process_calculation("divide", "6", "2") == ("OK", 3, "")

def test_batch_multiplication():

    assert process_calculation("multiply", "10", "2") == ("OK", 20, "")

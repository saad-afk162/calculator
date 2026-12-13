from batch_calculator import process_calculation

def test_batch_addition():

    assert process_calculation("add", "5", "4") == ("OK", 9, "")

from app import add
def test_add():
    assert add(5,8) == 13

def test_add_zero():
    assert add(10,0) == 10
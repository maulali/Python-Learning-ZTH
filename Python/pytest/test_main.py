from main import feedback, get_weather,add,divide
import pytest

def test_get_weather():
    assert get_weather(19)  == "Cold"
    assert get_weather(30)  == "Hot"
    
    
    
def get_feedback():
    
    assert feedback("ali") == 'aftab'
    
    
    
def test_add():
    assert add(2,3) == 5,"2+3 should be 5"
    assert add(1,1) == 2,"1+1 should be 2"
    assert add(0,0) == 0,"0+0 should be 0"
    
    
def test_divide():
    
    with pytest.raises(ValueError,match="cannot divide by zero"):
    
        divide(0,0)
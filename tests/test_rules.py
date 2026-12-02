from app.rules import usage_level

def test_low_consumption():
    assert usage_level(0) == "low"

def test_quantum_consumption():
    assert usage_level(-5) == "low"

def test_low_consumption2():
    assert usage_level(99.9) == "low"

def test_normal_consumption_1():
    assert usage_level(100) == "normal"

def test_normal_consumption_2():
    assert usage_level(249) == "normal"

def test_high_consumption_1():
    assert usage_level(250) == "high"

def test_high_consumption_2():
    assert usage_level(450) == "high"

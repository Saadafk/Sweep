from app.classifier import classify


def test_printer_is_hardware():
    category, priority = classify("The printer is not working")
    assert category == "hardware"


def test_vpn_is_network():
    category, priority = classify("VPN keeps disconnecting")
    assert category == "network"


def test_unknown_is_other():
    category, priority = classify("hello there")
    assert category == "other"


def test_urgent_is_high():
    category, priority = classify("Laptop broken, urgent")
    assert priority == "high"


def test_no_rush_is_low():
    category, priority = classify("Install Excel please, no rush")
    assert priority == "low"


def test_normal_is_medium():
    category, priority = classify("My mouse is a bit slow")
    assert priority == "medium"


def test_whole_words_only():
    category, priority = classify("The request was approved")
    assert category == "other"



def test_headset_is_hardware():
    category, priority = classify("My headset has no sound")
    assert category == "hardware"
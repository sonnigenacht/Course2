import utils # here we import utils.py where we have a condition


def test_root(): # it's important to name all functions like test_
    print("Testing for 25")
    utils.root()
    root_25 = utils.root(25)
    print("...got", root_25)
    assert root_25 == 5 # if this condition is FALSE - it will throw an assertion errors
    

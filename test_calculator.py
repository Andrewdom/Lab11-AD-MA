import unittest
from calculator import *

class TestCalculator(unittest.TestCase):
    ######### Partner 2
    def test_add(self): # 3 assertions
        self.assertEqual(add(3,2),5)
        self.assertEqual(add(-23,20),-3)
        self.assertEqual(add(-20,-20),-40)

    def test_subtract(self): # 3 assertions
        self.assertEqual(subtract(10,9),1)
        self.assertEqual(subtract(3,5),-2)
        self.assertEqual(subtract(1,-4),5)

    ######## Partner 1
    def test_multiply(self): # 3 assertions
        self.assertEqual(mul(5,1),5)
        self.assertEqual(mul(-5,1),-5)
        self.assertEqual(mul(-5,-1),5)

    def test_divide(self): # 3 assertions
        self.assertEqual(div(5,1),5)
        self.assertEqual(div(-5,1),-5)
        self.assertEqual(div(-5,-1),5)
    # ##########################

    ######## Partner 2
    def test_divide_by_zero(self): # 1 assertion
    #call division function inside, example:
        with self.assertRaises(ZeroDivisionError):
            div(5, 0)
    #     fill in code

    def test_logarithm(self): # 3 assertions
        self.assertEqual(logarithm(1, 10), 0)
        self.assertEqual(logarithm(10, 10), 1)
        self.assertEqual(logarithm(100, 10), 2)

    def test_log_invalid_base(self): # 1 assertion
        with self.assertRaises(ValueError):
            logarithm(10, 0)
    # ##########################
    
    ######## Partner 1
    def test_log_invalid_argument(self): # 1 assertion
        with self.assertRaises(ValueError):
            logarithm(0, 5)

    def test_hypotenuse(self): # 3 assertions
        self.assertEqual(hypotenuse(5,5),square_root(50))
        self.assertEqual(hypotenuse(1,1),square_root(2))
        self.assertEqual(hypotenuse(0,0),square_root(0))
    def test_sqrt(self): # 3 assertions
        # Test for invalid argument, example:
        with self.assertRaises(ValueError):
            square_root(-5)

        self.assertEqual(square_root(25), 5)
        self.assertEqual(square_root(0), 0)
    ##########################

# Do not touch this
if __name__ == "__main__":
    unittest.main()
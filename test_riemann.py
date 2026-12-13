import math,unittest
from riemann import riemann
class T(unittest.TestCase):
    def test_x2(self): self.assertAlmostEqual(riemann(lambda x:x*x,0,1,1000,"midpoint"),1/3,places=5)
    def test_sin(self): self.assertAlmostEqual(riemann(math.sin,0,math.pi,1000,"trapezoid"),2.0,places=5)
    def test_simpson(self): self.assertAlmostEqual(riemann(lambda x:x**3,0,1,10,"simpson"),0.25,places=10)
    def test_bracket(self):
        f=lambda x:x*x
        self.assertLess(riemann(f,0,1,10,"midpoint"),1/3)
        self.assertGreater(riemann(f,0,1,10,"trapezoid"),1/3)
    def test_validation(self):
        with self.assertRaises(ValueError): riemann(lambda x:x,0,1,0)
        with self.assertRaises(ValueError): riemann(lambda x:x,0,1,3,"simpson")
if __name__=="__main__": unittest.main()

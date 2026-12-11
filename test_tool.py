# Created and owned by Shoukhin.
import unittest
from tool import audit
def lane(i,w,n):return dict(id=i,weight=w,bytes=n)
def run(*items,limit=500):return audit(dict(lanes=list(items),max_deviation_basis_points=limit))
class Tests(unittest.TestCase):
    def test_exact(self):
        r=run(lane("a",1,100),lane("b",2,200),limit=0)
        self.assertTrue(r["passed"]);self.assertEqual(r["lanes"][0]["expected_share"],{"numerator":1,"denominator":3})
    def test_boundary(self):
        r=run(lane("a",1,55),lane("b",1,45))
        self.assertTrue(r["passed"]);self.assertEqual(r["lanes"][0]["deviation_basis_points"]["numerator"],500)
    def test_fail(self):self.assertFalse(run(lane("a",1,56),lane("b",1,44))["passed"])
    def test_zero(self):
        r=run(lane("a",1,0));self.assertFalse(r["passed"]);self.assertIsNone(r["lanes"][0]["observed_share"])
    def test_single(self):self.assertTrue(run(lane("a",5,1),limit=0)["passed"])
    def test_empty_lane(self):
        r=run(lane("a",1,100),lane("b",1,0))
        self.assertEqual(r["lanes"][1]["deviation_basis_points"]["numerator"],-5000)
    def test_order(self):
        a,b=lane("a",3,5),lane("b",1,2);self.assertEqual(run(a,b),run(b,a))
    def test_invalid(self):
        for lanes in ([],[lane("a",0,1)],[lane("a",1,-1)],[lane("a",True,1)],[lane("a",1,1)]*2):
            with self.assertRaises(ValueError):audit({"lanes":lanes})
        with self.assertRaises(ValueError):run(lane("a",1,1),limit=10001)

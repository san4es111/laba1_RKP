import unittest
from unittest.mock import call, patch
from calc.sorting import quick
from calc.equation import solve
a = 1
b = 2 
c = -3
class solve123(unittest.TestCase):
    def test_solve123(self):
        q = solve(a, b, c)[2]
        quick(q)
        w = [1, -3]
        quick(w)
        self.assertEqual(q, w)


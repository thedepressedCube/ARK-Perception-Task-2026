"""Run with python test_project.py. No network or trained weights required."""
import sys,unittest
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'flow'))
from lk import verified,forecast

class Verification(unittest.TestCase):
    def test_translation(self):
        rng=np.random.default_rng(9)
        a=rng.normal(120,40,(80,80))
        a=sum(np.roll(a,(i,j),(0,1)) for i in range(3) for j in range(3))/9
        b=np.roll(a,(1,1),(0,1))
        p,q,_=verified(a,b,np.array([[21,26],[44,44],[50,55]],float))
        self.assertEqual(len(q),3)
        np.testing.assert_allclose(q-p,1,atol=.08)

    def test_flat(self):
        a=np.ones((50,50))
        self.assertEqual(len(verified(a,a,np.array([[20,20]]))[0]),0)

    def test_approach(self):
        t=np.arange(4.)
        p=np.array([[[x,2],[10-x,2]] for x in t])
        self.assertAlmostEqual(forecast(t,p)['time'],5)
        with self.assertRaises(ValueError):forecast(t,p[::-1])

if __name__=='__main__':unittest.main(verbosity=2)

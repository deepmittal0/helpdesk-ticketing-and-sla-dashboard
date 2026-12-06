import unittest
from sla_analysis import breach,summarize
class TestSLA(unittest.TestCase):
    def test_breach(self): self.assertEqual(breach(72,60),12)
    def test_equal(self): self.assertEqual(breach(60,60),0)
    def test_early(self): self.assertEqual(breach(1,60),0)
    def test_empty(self): self.assertIsNone(summarize([])["compliance_pct"])
    def test_compliance(self): self.assertEqual(summarize([(1,2),(3,2)])["compliance_pct"],50)
    def test_negative(self):
        with self.assertRaises(ValueError): breach(-1,1)

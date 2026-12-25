import unittest
from tools import parse_expense,khata_summary,scam_score,make_letter,study_plan
class T(unittest.TestCase):
 def test_expense(self): self.assertEqual(parse_expense("spent 200 food")["category"],"food")
 def test_summary(self): self.assertEqual(khata_summary([{"amount":100,"category":"food"},{"amount":50,"category":"food"}])["total"],150)
 def test_scam(self): self.assertEqual(scam_score("URGENT bank blocked click link share OTP 123456")["level"],"high")
 def test_letter(self): self.assertIn("No Objection",make_letter("noc","Tirth","internship"))
 def test_plan(self): self.assertEqual(len(study_plan(["a","b","c"],2)),2)
if __name__=="__main__": unittest.main()

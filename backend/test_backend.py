import os, tempfile, unittest
os.environ["ORBIT_DB"] = tempfile.mktemp(suffix=".db")
import server
class TestOrbit(unittest.TestCase):
    def test_scam_high(self): self.assertEqual(server.scam_check("URGENT! Your KYC blocked, click here http://bit.ly/x share OTP")["risk"], "high")
    def test_scam_low(self): self.assertEqual(server.scam_check("Hi, meeting at 5 pm")["risk"], "low")
    def test_route(self):
        self.assertEqual(server.route_intent("spent 200 on food")["tool"], "khata")
        self.assertEqual(server.route_intent("generate a photo of a cat")["tool"], "photo")
        self.assertEqual(server.route_intent("hello")["tool"], "chat")
    def test_letter(self): self.assertIn("Tirth Darji", server.make_letter("noc", "Tirth Darji")["letter"])
    def test_khata_sqlite(self):
        server.khata_add(200, "Food", "lunch"); server.khata_add(50, "Travel")
        data = server.khata_list(); self.assertEqual(data["total"], 250); self.assertEqual(len(data["entries"]), 2)
if __name__ == "__main__": unittest.main()

"""Orbit AI backend — Python stdlib only (no pip install needed).
Real API: health, intent router, scam check, letter generator, khata CRUD (SQLite).
Run: python3 backend/server.py  -> http://localhost:8000/health
Frontend works without it; src/api-client.ts falls back gracefully.
"""
import json, os, re, sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

DB = os.environ.get("ORBIT_DB", os.path.join(os.path.dirname(__file__), "orbit.db"))
SCHEMA = open(os.path.join(os.path.dirname(__file__), "schema.sql")).read()

def db():
    conn = sqlite3.connect(DB); conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA); return conn

SCAM_WORDS = ["otp", "kyc", "lottery", "winner", "urgent", "click here", "account blocked", "refund", "prize", "verify now"]
def scam_check(text):
    hits = [w for w in SCAM_WORDS if w in text.lower()]
    links = bool(re.search(r"https?://|bit\.ly|tinyurl", text.lower()))
    score = min(100, len(hits) * 25 + (30 if links else 0))
    return {"score": score, "risk": "high" if score >= 50 else "medium" if score >= 25 else "low", "signals": hits, "has_link": links}

def route_intent(text):
    t = text.lower()
    rules = [("photo", ["photo", "image", "picture", "draw"]), ("khata", ["spent", "expense", "khata", "paid"]),
             ("letter", ["letter", "noc", "application"]), ("sos", ["sos", "safe walk", "help me"]),
             ("scam", ["scam", "sms", "message check"]), ("study", ["study", "exam", "notes"]),
             ("health", ["medicine", "reminder", "water"]), ("mood", ["sad", "happy", "mood", "bored"])]
    for tool, keys in rules:
        if any(k in t for k in keys): return {"tool": tool, "confidence": 0.9}
    return {"tool": "chat", "confidence": 0.5}

def make_letter(kind, name, extra=""):
    templates = {
        "noc": f"To Whom It May Concern,\n\nThis is to certify that {name} has no objection from our side {extra}.\n\nSincerely,\n{name}",
        "leave": f"Respected Sir/Madam,\n\nI, {name}, request leave {extra}. Kindly grant the same.\n\nThank you,\n{name}",
    }
    return {"kind": kind, "letter": templates.get(kind, templates["leave"])}

def khata_add(amount, category="Other", note=""):
    conn = db(); cur = conn.execute("INSERT INTO khata_entries(amount,category,note) VALUES(?,?,?)", (float(amount), category, note))
    conn.commit(); row = dict(conn.execute("SELECT * FROM khata_entries WHERE id=?", (cur.lastrowid,)).fetchone()); conn.close(); return row

def khata_list():
    conn = db(); rows = [dict(r) for r in conn.execute("SELECT * FROM khata_entries ORDER BY id DESC")]
    total = conn.execute("SELECT COALESCE(SUM(amount),0) FROM khata_entries").fetchone()[0]; conn.close()
    return {"entries": rows, "total": total}

class Handler(BaseHTTPRequestHandler):
    def _json(self, obj, code=200):
        body = json.dumps(obj).encode(); self.send_response(code)
        self.send_header("Content-Type", "application/json"); self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/health": self._json({"status": "ok", "service": "orbit-ai-backend", "tools": 11})
        elif path == "/api/khata": self._json(khata_list())
        else: self._json({"error": "not found"}, 404)
    def do_POST(self):
        path = urlparse(self.path).path
        data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        if path == "/api/route": self._json(route_intent(data.get("text", "")))
        elif path == "/api/scam-check": self._json(scam_check(data.get("text", "")))
        elif path == "/api/letter": self._json(make_letter(data.get("kind", "leave"), data.get("name", "Tirth Darji"), data.get("extra", "")))
        elif path == "/api/khata": self._json(khata_add(data["amount"], data.get("category", "Other"), data.get("note", "")), 201)
        else: self._json({"error": "not found"}, 404)
    def log_message(self, *a): pass

if __name__ == "__main__":
    print("Orbit backend on http://localhost:8000"); HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()

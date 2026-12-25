"""Pure tool logic for Orbit AI backend: khata, scam shield, letters, study."""
import re
from collections import defaultdict

def parse_expense(text):
    m=re.search(r"(\d+(?:\.\d+)?)",text or "")
    if not m: return None
    amount=float(m.group(1)); low=text.lower()
    cat=next((c for c in ["food","travel","college","shopping","health","bills"] if c in low),"other")
    return {"amount":amount,"category":cat,"note":text.strip()}
def khata_summary(rows):
    by=defaultdict(float); total=0.0
    for r in rows:
        by[r["category"]]+=float(r["amount"]); total+=float(r["amount"])
    top=max(by,key=by.get) if by else None
    return {"total":round(total,2),"by_category":dict(by),"top_category":top,"count":len(rows)}
SCAM_PATTERNS=[(r"otp|one.time password",35),(r"urgent|immediately|blocked|suspended",20),
 (r"click|link|bit\.ly|tinyurl",20),(r"prize|winner|lottery|free money",25),
 (r"bank|kyc|verify your account",20),(r"\b\d{4,6}\b.*share|share.*\b\d{4,6}\b",30)]
def scam_score(text):
    low=(text or "").lower(); score=0; hits=[]
    for pat,pts in SCAM_PATTERNS:
        if re.search(pat,low): score+=pts; hits.append(pat)
    score=min(score,100)
    level="high" if score>=60 else "medium" if score>=30 else "low"
    return {"score":score,"level":level,"signals":hits,
            "advice":"Do not click links or share OTPs. Verify via official app/number." if score>=30 else "Looks low risk, still verify sender."}
def make_letter(kind,name,detail):
    subjects={"noc":"Request for No Objection Certificate","leave":"Leave Application","bonafide":"Request for Bonafide Certificate"}
    subj=subjects.get(kind.lower(),"Application")
    return (f"Subject: {subj}\n\nRespected Sir/Madam,\n\nI, {name}, request you to kindly "
            f"consider my application regarding {detail}. I shall be grateful for your approval.\n\n"
            f"Yours faithfully,\n{name}")
def study_plan(topics,days):
    topics=[t.strip() for t in topics if t.strip()]; days=max(1,int(days))
    plan=[[] for _ in range(days)]
    for i,t in enumerate(topics): plan[i%days].append(t)
    return [{"day":i+1,"topics":p,"revision":plan[i-1] if i else []} for i,p in enumerate(plan)]
def mood_plan(mood,budget):
    ideas={"sad":["park walk","favourite snack","call a friend"],"happy":["celebrate with friends","photo walk"],
           "bored":["try a new cafe","city explorer route"],"tired":["rest","light stretch","early sleep"]}
    return {"mood":mood,"budget":budget,"ideas":ideas.get(mood.lower(),ideas["bored"])}

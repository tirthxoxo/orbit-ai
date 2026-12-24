"""Sahay AI agent router — free local LLM via Ollama, multi-tool."""
import re
TOOLS = ["document","letter","photo","story","khata","health","study","scam"]
def route(text: str) -> str:
    t = text.lower()
    if any(k in t for k in ["scam","sms","link","challan"]): return "scam"
    if any(k in t for k in ["photo","passport","poster","restore"]): return "photo"
    if any(k in t for k in ["expense","khata","udhaar","spent"]): return "khata"
    if any(k in t for k in ["medicine","health","reminder"]): return "health"
    if any(k in t for k in ["notes","study","quiz","summary"]): return "study"
    if any(k in t for k in ["story","grandmother","grandfather","dada","dadi"]): return "story"
    if any(k in t for k in ["letter","application","noc"]): return "letter"
    return "document"
if __name__ == "__main__":
    print(route(input("Ask Sahay: ")))

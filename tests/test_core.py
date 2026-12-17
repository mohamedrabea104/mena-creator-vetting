import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from creator_core import evaluate, parse_brief

def test_strong_fit():
    out = evaluate("Crypto exchange, MENA Arabic audience, budget $800, 8 X posts, followers 36000")
    assert "STRONG FIT" in out and "$800" in out

def test_red_flag_rejects():
    out = evaluate("Token launch, budget $5000, 4 X posts, guaranteed returns 100x")
    assert "REJECT" in out

def test_underpaid_negotiate_or_weak():
    out = evaluate("Web3 project Egypt, budget $100, 8 X posts")
    assert "Fair total: $800" in out

def test_parse_k_suffix():
    assert parse_brief("followers 36k")["followers"] == 36000

def test_sample_demo_without_brief():
    out = evaluate("sample")
    assert "worked sample verdict" in out and "STRONG FIT" in out and "ASI:One login" in out

def test_arabic_brief_keywords():
    b = parse_brief("منصة تداول كريبتو للجمهور العربي في مصر")
    assert b["mena"] and b["crypto"]

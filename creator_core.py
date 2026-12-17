"""Deterministic core for Creator Agent: vet a MENA crypto creator partnership.
No LLM, no network — every score is auditable from the inputs."""
import re

RATE_CARD = {  # USD per deliverable, MENA crypto creator market anchors (configurable)
    "x_post": 100, "x_thread": 180, "telegram_post": 60,
    "youtube_short": 150, "youtube_video": 400, "ama": 250,
}
RED_FLAGS = ["guaranteed returns", "guaranteed profit", "100x", "risk-free",
             "send seed", "private key", "double your", "no kyc casino"]

def _num(text, *keys):
    for k in keys:
        m = re.search(k + r"\s*[:=]?\s*\$?\s*(\d[\d,]*(?:\.\d+)?)\s*([km])?", text, re.I) or re.search(r"(\d[\d,]*(?:\.\d+)?)\s*([km])?\s*" + k, text, re.I)
        if m:
            v = float(m.group(1).replace(",", ""))
            return v * (1000 if (m.group(2) or "").lower() == "k" else
                        1_000_000 if (m.group(2) or "").lower() == "m" else 1)
    return None

def parse_brief(text):
    t = text.lower()
    deliverables = {}
    for name, pats in [("x_post", [r"(\d+)\s*(?:x|twitter)\s*posts?"]),
                       ("x_thread", [r"(\d+)\s*(?:x\s*)?threads?"]),
                       ("telegram_post", [r"(\d+)\s*(?:telegram|tg)\s*posts?"]),
                       ("youtube_short", [r"(\d+)\s*(?:youtube\s*)?shorts?"]),
                       ("youtube_video", [r"(\d+)\s*(?:youtube\s*)?(?:videos?|reviews?)"]),
                       ("ama", [r"(\d+)\s*amas?"])]:
        for p in pats:
            m = re.search(p, t)
            if m: deliverables[name] = int(m.group(1))
    return {
        "budget": _num(t, "budget"),
        "followers": _num(t, "followers", "audience"),
        "deliverables": deliverables,
        "mena": bool(re.search(r"mena|arab|egypt|gulf|saudi|uae|arabic|عرب|مصر|الخليج|السعودية|الإمارات|الامارات", t)),
        "crypto": bool(re.search(r"crypto|exchange|web3|token|defi|trading|كريبتو|عملات رقمية|منصة تداول|تداول", t)),
        "red_flags": [f for f in RED_FLAGS if f in t],
        "timeline_days": _num(t, "timeline", "days"),
    }

SAMPLE_BRIEF = ("Crypto exchange targeting MENA Arabic audience, "
                "budget $800, 8 X posts, 36000 followers")

def evaluate(text):
    # v2 (feedback-linked): testers hit the ASI:One sign-in wall with no demo,
    # so "sample"/"demo"/"help" returns a full worked verdict immediately,
    # and every reply states the exact sample input to copy.
    if re.search(r"\b(sample|demo|example|help|how|test)\b|مثال|تجربة|مساعدة",
                 text.strip().lower()) and not parse_brief(text)["deliverables"]:
        return ("No brief needed for a demo — here is a worked sample verdict.\n"
                f"Sample input: \"{SAMPLE_BRIEF}\"\n\n"
                + evaluate(SAMPLE_BRIEF)
                + "\n\nNow paste your own brief in the same shape: project, "
                  "budget, deliverables (e.g. '8 X posts'), audience region "
                  "(Arabic/English contracts both supported), timeline. "
                  "Note: chatting live in ASI:One requires an ASI:One login; "
                  "this sample shows the full output without one.")
    b = parse_brief(text)
    fair = sum(RATE_CARD[k] * v for k, v in b["deliverables"].items())
    score, reasons = 0, []
    if b["mena"]: score += 25; reasons.append("MENA/Arabic audience match (+25)")
    if b["crypto"]: score += 25; reasons.append("Crypto/Web3 vertical match (+25)")
    if b["deliverables"]: score += 15; reasons.append("Concrete deliverables specified (+15)")
    if b["budget"] and fair:
        ratio = b["budget"] / fair
        pts = 25 if ratio >= 1 else 15 if ratio >= 0.7 else 5 if ratio >= 0.4 else 0
        score += pts; reasons.append(f"Budget ${b['budget']:,.0f} vs fair value ${fair:,.0f} = {ratio:.0%} (+{pts})")
    elif fair:
        reasons.append(f"No budget given; fair value of deliverables is ${fair:,.0f}")
    if b["followers"]:
        pts = 10 if b["followers"] >= 20000 else 5 if b["followers"] >= 5000 else 0
        score += pts; reasons.append(f"Audience {b['followers']:,.0f} followers (+{pts})")
    if b["red_flags"]:
        score -= 30 * len(b["red_flags"])
        reasons.append("RED FLAGS: " + ", ".join(b["red_flags"]) + f" (-{30*len(b['red_flags'])})")
    score = max(0, min(100, score))
    verdict = ("REJECT — red flags present" if b["red_flags"] else
               "STRONG FIT — proceed to contract" if score >= 75 else
               "NEGOTIATE — viable with better terms" if score >= 50 else
               "WEAK FIT — ask for budget/deliverables or pass")
    lines = [f"Creator Agent verdict: {verdict} (fit score {score}/100)", ""]
    lines += ["- " + r for r in reasons]
    if fair:
        lines += ["", "Rate-card breakdown:"]
        lines += [f"- {k.replace('_',' ')} x{v} @ ${RATE_CARD[k]} = ${RATE_CARD[k]*v:,}"
                  for k, v in b["deliverables"].items()]
        lines.append(f"Fair total: ${fair:,}")
    if not b["red_flags"] and score >= 50:
        lines += ["", "Ready-to-send reply:",
                  f"\"Thanks for reaching out. Based on the deliverables, our rate is ${fair:,} "
                  "paid upfront in USDT, with a fixed monthly option if you want ongoing coverage. "
                  "Send the brief and timeline and we'll confirm slots.\""]
    if not b["budget"] or not b["deliverables"]:
        lines += ["", "To score precisely, send: project, budget, deliverables "
                  "(e.g. '8 X posts, 2 Telegram posts'), audience region, timeline.",
                  f"Copy-paste sample: \"{SAMPLE_BRIEF}\" — or send 'sample' "
                  "for a full worked verdict. Arabic and English briefs both work."]
    return "\n".join(lines)

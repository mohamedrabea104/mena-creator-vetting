# Creator Agent — Merry Shipmas (Fetch.ai "Get your agent hired")

An ASI:One agent a brand hires to vet a MENA crypto creator partnership in one chat:
fit score (0-100) with auditable reasons, rate-card pricing, red-flag rejection,
and a ready-to-send negotiation reply. Deterministic core — no LLM guessing at money.

## Try it (in ASI:One, once deployed)
Chatting live requires an ASI:One login — stated upfront after tester
feedback. No login needed to judge the output: the full sample verdict is
below, and sending `sample` (or `مثال`) to the agent returns it instantly.
Arabic and English briefs/contracts are both supported.

Sample input:
> Crypto exchange targeting MENA Arabic audience, budget $800, 8 X posts, 36000 followers

Sample verdict (actual agent output):
```
Creator Agent verdict: STRONG FIT — proceed to contract (fit score 100/100)
- MENA/Arabic audience match (+25)
- Crypto/Web3 vertical match (+25)
- Concrete deliverables specified (+15)
- Budget $800 vs fair value $800 = 100% (+25)
- Audience 36,000 followers (+10)
Rate-card breakdown: x post x8 @ $100 = $800 — Fair total: $800
Ready-to-send reply: "Thanks for reaching out. Based on the deliverables,
our rate is $800 paid upfront in USDT, with a fixed monthly option if you
want ongoing coverage. Send the brief and timeline and we'll confirm slots."
```
Other sample questions: "Is this brand deal a scam? Token launch, budget
$5000, 4 X posts, guaranteed returns 100x" → REJECT with red flags named.
"Web3 project Egypt, budget $100, 8 X posts" → fair total $800 shown with
negotiation framing.

## Run tests
    python -m pytest tests/ -q

## Deploy (hosted Agentverse)
Paste `agent.py` + `creator_core.py` into a hosted agent (Chat Protocol enabled),
start it, then chat via ASI:One. Hosted code must not call `Agent()`/`agent.run()`.

## Demo script (60s)
1. Send the strong-fit brief above → verdict + breakdown + reply draft.
2. Send a "guaranteed returns 100x" brief → instant REJECT with flags named.
3. Send a $100-for-8-posts brief → fair total $800 shown, negotiation framing.

## Live
- ASI:One: https://asi1.ai/ai/agent1qd994d6lf5em2vey3mfq56mwtkwekp4vat4l2pqcz5z53wte8hrtjtz90y6
- Agentverse: https://agentverse.ai/agents/details/agent1qd994d6lf5em2vey3mfq56mwtkwekp4vat4l2pqcz5z53wte8hrtjtz90y6/profile
- Address: agent1qd994d6lf5em2vey3mfq56mwtkwekp4vat4l2pqcz5z53wte8hrtjtz90y6

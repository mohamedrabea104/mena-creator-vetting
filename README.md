# Creator Agent — Merry Shipmas (Fetch.ai "Get your agent hired")

An ASI:One agent a brand hires to vet a MENA crypto creator partnership in one chat:
fit score (0-100) with auditable reasons, rate-card pricing, red-flag rejection,
and a ready-to-send negotiation reply. Deterministic core — no LLM guessing at money.

## Try it (in ASI:One, once deployed)
> Crypto exchange targeting MENA Arabic audience, budget $800, 8 X posts, 36000 followers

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

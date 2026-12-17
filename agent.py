"""Creator Agent — hosted Agentverse agent (Chat Protocol / ASI:One).
Hosted rules: no Agent() instantiation, no agent.run() — platform provides `agent`."""
from datetime import datetime, timezone
from uuid import uuid4
from uagents import Context, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement, ChatMessage, TextContent, chat_protocol_spec)
from creator_core import evaluate

protocol = Protocol(spec=chat_protocol_spec)

def _text(msg):
    return " ".join(c.text for c in msg.content if isinstance(c, TextContent)).strip()

@protocol.on_message(ChatMessage)
async def handle_message(ctx: Context, sender: str, msg: ChatMessage):
    await ctx.send(sender, ChatAcknowledgement(
        timestamp=datetime.now(timezone.utc), acknowledged_msg_id=msg.msg_id))
    text = _text(msg)
    reply = (evaluate(text) if text else
             "Hire me to vet a MENA crypto creator deal (Arabic/English briefs "
             "both work). Send 'sample' for a full worked verdict, or paste a "
             "brief like: \"Crypto exchange targeting MENA Arabic audience, "
             "budget $800, 8 X posts, 36000 followers\".")
    await ctx.send(sender, ChatMessage(
        timestamp=datetime.now(timezone.utc), msg_id=uuid4(),
        content=[TextContent(type="text", text=reply)]))

@protocol.on_message(ChatAcknowledgement)
async def handle_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
    ctx.logger.info(f"ack from {sender}: {msg.acknowledged_msg_id}")

agent.include(protocol, publish_manifest=True)  # noqa: F821 — provided by Agentverse

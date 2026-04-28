from telethon import TelegramClient, events
import re

# 🔐 Your API details
api_id = 35433634
api_hash = "a9468f9a7654ae557f8eb8ce74b2c79f"

# 📡 Channels
source_channel = -1001584939836
target_channel = -1003864471994

# 🤖 Client
client = TelegramClient("session", api_id, api_hash)


# 📊 PARSE SIGNAL
def parse_signal(text):
    text = text.upper()

    # Detect BUY / SELL
    signal = re.search(r"\b(BUY|SELL)\b", text)

    # Detect ENTRY (example: ENTRY 4716-18)
    entry = re.search(r"ENTRY\s+([\d\-]+)", text)

    # Detect SL (example: SL 4733)
    sl = re.search(r"SL\s+(\d+)", text)

    # Detect all TP values
    tps = re.findall(r"TP\s+(\d+)", text)

    return {
        "signal": signal.group(1) if signal else "",
        "ticker": "XAUUSD",
        "entry": entry.group(1) if entry else "",
        "sl": sl.group(1) if sl else "",
        "tps": tps
    }


# ✍️ FORMAT MESSAGE (CLEAN)
def format_message(data):
    tp_lines = "\n".join([f"TP {tp}" for tp in data["tps"]])

    return f"""XAUUSD {data['signal']}

ENTRY {data['entry']}
SL {data['sl']}
{tp_lines}"""


# 🔁 LISTENER
@client.on(events.NewMessage(chats=source_channel))
async def handler(event):
    text = event.message.message

    if not text:
        return

    data = parse_signal(text)

    # Only send if valid signal
    if data["signal"] and data["entry"] and data["sl"]:
        msg = format_message(data)
        await client.send_message(target_channel, msg)


# ▶️ START BOT
client.start()
print("Bot running...")
client.run_until_disconnected()
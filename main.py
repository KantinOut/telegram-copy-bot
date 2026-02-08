from telethon import TelegramClient, events
import os

api_id = int(os.environ.get("API_ID"))
api_hash = os.environ.get("API_HASH")

SOURCE_CHANNEL = os.environ.get("SOURCE_CHANNEL")
TARGET_CHANNEL = os.environ.get("TARGET_CHANNEL")

FOOTER = os.environ.get("FOOTER", "\n\n@b_kanalı")

client = TelegramClient("session", api_id, api_hash)

@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def handler(event):
    msg = event.message

    try:
        if msg.text:
            new_text = msg.text + FOOTER
            await client.send_message(TARGET_CHANNEL, new_text)

        elif msg.media:
            caption = msg.text or ""
            caption = caption + FOOTER
            await client.send_file(
                TARGET_CHANNEL,
                msg.media,
                caption=caption
            )

    except Exception as e:
        print("ERROR:", e)

client.start()
client.run_until_disconnected()

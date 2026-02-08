from telethon import TelegramClient, events

api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")

session_name = "session"

SOURCE_CHANNELS = [
    "monocler_333",
    "mtletse",
    "boucy_meatballs",
]

TARGET_CHANNEL = "lifelesman"
TAG = "@lifelesman"

client = TelegramClient(session_name, api_id, api_hash)

@client.on(events.NewMessage(chats=SOURCE_CHANNELS))
async def handler(event):
    try:
        msg = event.message

        if msg.media:
            await client.send_file(
                TARGET_CHANNEL,
                msg.media,
                caption=TAG
            )
        else:
            pass

    except Exception as e:
        print("ERROR:", e)

client.start()
client.run_until_disconnected()

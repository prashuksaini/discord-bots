import os
import discord

# ===== SET INTENTS =====
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# ===== READY EVENT =====
@client.event
async def on_ready():
    print(f"{client.user} is online!")

# ===== MESSAGE HANDLER =====
@client.event
async def on_message(message):
    # ignore messages from bots
    if message.author.bot:
        return

    # list of laugh triggers
    laugh_triggers = ["lol", "haha", "hehe", "😂", "🤣", "😆"]

    # check if any trigger is in message
    if any(trigger in message.content.lower() for trigger in laugh_triggers):
        await message.channel.send("Why are you laughing? GAY 🤨")

# ===== RUN BOT =====
client.run(os.getenv("LAUGH_TOKEN"))

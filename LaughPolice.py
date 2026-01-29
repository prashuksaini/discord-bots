import os
import discord

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print("Bot is ready")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if "lol" in message.content.lower():
        await message.channel.send("Why are you laughing? 🤨")

client.run(os.getenv("LAUGH_TOKEN"))

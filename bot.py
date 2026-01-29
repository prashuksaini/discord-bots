import os
import discord
from discord.ext import tasks
from datetime import datetime, time, timedelta
import pytz
import random

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# ===== SETTINGS =====
CHANNEL_ID = 1444394119895187627
JST = pytz.timezone("Asia/Tokyo")

EVENTS = [
    ("Monday", time(20, 0), "SCRAMBLE GUYS PLEASE COME AND JOIN"),
    ("Tuesday", time(21, 0), "INVASION GUYS PLEASE COME AND JOIN"),
    ("Wednesday", time(21, 0), "TRAP GUYS PLEASE COME AND JOIN"),
    ("Friday", time(20, 0), "CHALLENGE ARENA GUYS PLEASE COME AND JOIN"),
]

DONATION_MESSAGE = "💰 PLEASE DONATE YOUR 2K DONATION IN THE CAMP VAULT 💰"
daily_donation_times = []

@client.event
async def on_ready():
    print("Camp Manager Bot is ONLINE")
    generate_daily_donation_times()
    event_checker.start()
    donation_checker.start()

# ===== RANDOM DONATION TIMES =====
def generate_daily_donation_times():
    global daily_donation_times
    daily_donation_times = []

    for _ in range(8):
        hour = random.randint(9, 23)   # Between 9 AM – 11 PM JST
        minute = random.randint(0, 59)
        daily_donation_times.append((hour, minute))

    print("Today's donation times:", daily_donation_times)

# ===== EVENT ANNOUNCER =====
@tasks.loop(minutes=1)
async def event_checker():
    now = datetime.now(JST)
    channel = client.get_channel(CHANNEL_ID)

    if not channel:
        return

    for day, event_time, message in EVENTS:
        # 03:00 AM JST
        if now.strftime("%A") == day and now.hour == 3 and now.minute == 0:
            await channel.send(
                f"📢 **TODAY'S EVENT** 📢\n{message}\n🕒 {event_time.strftime('%H:%M')} JST"
            )

        # 10 minutes before event
        event_dt = JST.localize(datetime.combine(now.date(), event_time))
        reminder_dt = event_dt - timedelta(minutes=10)

        if (
            now.strftime("%A") == day
            and now.hour == reminder_dt.hour
            and now.minute == reminder_dt.minute
        ):
            await channel.send(
                f"⏰ **10 MINUTES LEFT!** ⏰\n{message}"
            )

# ===== DONATION ANNOUNCER =====
@tasks.loop(minutes=1)
async def donation_checker():
    now = datetime.now(JST)
    channel = client.get_channel(CHANNEL_ID)

    if not channel:
        return

    # Reset times at midnight
    if now.hour == 0 and now.minute == 0:
        generate_daily_donation_times()

    if (now.hour, now.minute) in daily_donation_times:
        await channel.send(DONATION_MESSAGE)
        daily_donation_times.remove((now.hour, now.minute))

client.run(os.getenv("BOT_TOKEN"))


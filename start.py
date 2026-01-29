import subprocess

subprocess.Popen(["python", "bot.py"])
subprocess.Popen(["python", "LaughPolice.py"])

# Keep the script alive forever
import time
while True:
    time.sleep(60)

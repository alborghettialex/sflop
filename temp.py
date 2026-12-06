import os
import requests
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("TELEGRAM_BOT_TOKEN")

url = f"https://api.telegram.org/bot{token}/getUpdates"

data = requests.get(url).json()
print(data)

for update in data.get("result", []):
    chat = update["message"]["chat"]
    print(chat["title"], chat["id"])

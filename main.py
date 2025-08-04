import requests
import time
from telegram import Bot

# Replace with your bot token and chat ID
TELEGRAM_BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

bot = Bot(token=TELEGRAM_BOT_TOKEN)
last_seen_project = None

def get_launchpool_projects():
    url = "https://www.binance.com/bapi/composite/v1/public/cms/article/list/query"
    params = {
        "type": "1",
        "catalogId": "48f43136d9824c35872b04e59b58a155",  # Launchpool/Launchpad category
        "pageSize": "5",
        "pageNo": "1"
    }
    headers = {
        "Content-Type": "application/json"
    }
    response = requests.get(url, headers=headers, params=params)
    data = response.json()
    return data.get("data", {}).get("articles", [])

def check_new_project():
    global last_seen_project
    projects = get_launchpool_projects()
    if not projects:
        return

    latest = projects[0]
    latest_title = latest.get("title")

    if latest_title != last_seen_project:
        last_seen_project = latest_title
        url = f"https://www.binance.com/en/feed/post/{latest.get('id')}"
        message = f"🚀 *New Binance Launchpool/Launchpad Project!*\n\n{latest_title}\n\n🔗 {url}"
        bot.send_message(chat_id=CHAT_ID, text=message, parse_mode="Markdown")

while True:
    try:
        check_new_project()
    except Exception as e:
        print(f"Error: {e}")
    time.sleep(300)  # check every 5 minutes

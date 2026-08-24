import requests
import httpx
import sys

from database import *
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from config import WEBHOOK_URL_ENV

def send_discord():
    data = getdb()
    opggurl = f"https://op.gg/lol/summoners/jp/{data[0][2]}-{data[0][3]}"
    WEBHOOK_URL = WEBHOOK_URL_ENV

    win = "VICTORY"
    if (data[0][1] == 1):
        win = "🏆VICTORY"
    else:
        win = "💀DEFEAT"

    # カード形式（Embed）のデータ
    payload = {
        "username": "なかざわ敗北bot", 
        "embeds": [
            {
                "color": 3066993, 
                "fields": [
                    {"name": "アカウント", "value": data[0][2]},
                    {"name": "使用チャンピオン", "value": data[0][0], "inline": True},
                    {"name": "勝敗", "value": win, "inline": True},
                    {"name": "OPGG", "value": opggurl},
                ],
                "footer": {"text": "Notification System"},
            }
        ],
    }
    requests.post(WEBHOOK_URL, json=payload)
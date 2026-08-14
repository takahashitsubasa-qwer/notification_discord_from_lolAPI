import requests
import httpx
import sys

from database import *
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from config import WEBHOOK_URL_ENV

def send_discord():
    WEBHOOK_URL = WEBHOOK_URL_ENV
    win = "VICTORY"
    if (data[0][1] == 1):
        win = "VICTORY"
    else:
        win = "DEFEAT"
    # カード形式（Embed）のデータ
    payload = {
        "username": "LoL戦績Bot",  # 発言者名も自由に変えられます
        "embeds": [
            {
                "color": 3066993,  # 枠線の色（16進数のカラーコードを数値化したもの）
                "fields": [
                    {"name": "使用チャンピオン", "value": data[0][0], "inline": True},
                    {"name": "勝敗", "value": win, "inline": True},
                ],
                "footer": {"text": "Notification System"},
            }
        ],
    }
    requests.post(WEBHOOK_URL, json=payload)
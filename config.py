import os
from dotenv import load_dotenv

load_dotenv()

# 変数として保持する
API_KEY_ENV = os.getenv("API_KEY_ENV")

GAME_NAME_ENV = os.getenv("GAME_NAME_ENV")
TAG_LINE_ENV = os.getenv("TAG_LINE_ENV")

WEBHOOK_URL_ENV = os.getenv("WEBHOOK_URL_ENV")
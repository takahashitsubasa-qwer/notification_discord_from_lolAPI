import os
from dotenv import load_dotenv

load_dotenv()

API_KEY_ENV = os.getenv("API_KEY_ENV")

headers = {
    "X-Riot-Token": API_KEY_ENV
}

GAME_NAME_ENV = os.getenv("GAME_NAME_ENV")
TAG_LINE_ENV = os.getenv("TAG_LINE_ENV")

GAME_NAME_ENV_1 = os.getenv("GAME_NAME_ENV_1")
TAG_LINE_ENV_1 = os.getenv("TAG_LINE_ENV_1")

GAME_NAME_ENV_2 = os.getenv("GAME_NAME_ENV_2")
TAG_LINE_ENV_2 = os.getenv("TAG_LINE_ENV_2")

GAME_NAME_ENV_3 = os.getenv("GAME_NAME_ENV_3")
TAG_LINE_ENV_3 = os.getenv("TAG_LINE_ENV_3")

GAME_NAME_ENV_4 = os.getenv("GAME_NAME_ENV_4")
TAG_LINE_ENV_4 = os.getenv("TAG_LINE_ENV_4")

WEBHOOK_URL_ENV = os.getenv("WEBHOOK_URL_ENV")
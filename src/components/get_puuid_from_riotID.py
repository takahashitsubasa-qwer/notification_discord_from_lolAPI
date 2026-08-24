import httpx
import sys
import requests

from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from config import *


def get_puuid_from_riotID(number):
    game_names = [GAME_NAME_ENV, GAME_NAME_ENV_1, GAME_NAME_ENV_2, GAME_NAME_ENV_3, GAME_NAME_ENV_4]
    tag_lines = [TAG_LINE_ENV, TAG_LINE_ENV_1, TAG_LINE_ENV_2, TAG_LINE_ENV_3, TAG_LINE_ENV_4]

    account_url = f"https://asia.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{game_names[number]}/{tag_lines[number]}"
    puuid_response = requests.get(account_url, headers=headers)
    account_date = puuid_response.json()
    puuid = account_date["puuid"]

    timeout_setting = httpx.Timeout(20.0, connect=10.0)

    return puuid
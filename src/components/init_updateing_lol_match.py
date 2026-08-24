import httpx
import sys
import requests

from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from config import *

def init_updateing_lol_match(puuid):
    #updateing_lol_match初期値設定
    match_url = f"https://asia.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?count={1}"
    match_response = requests.get(match_url, headers=headers)
    updateing_latest_match = match_response.json()
    updateing_latest_match_str = updateing_latest_match[0]
    
    timeout_setting = httpx.Timeout(20.0, connect=10.0)

    return updateing_latest_match_str
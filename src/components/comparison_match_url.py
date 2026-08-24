import httpx
import sys
import requests

from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from config import *

def comparision_match_url(puuid):
    match_url = f"https://asia.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?count={1}"
    match_response = await client.get(match_url, headers=headers)
    match_response_data = match_response.json()
    match_response_data_str = match_response_data[0]
    return match_response_data_str
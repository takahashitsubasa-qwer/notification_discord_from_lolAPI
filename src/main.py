import requests
import datetime
import asyncio
import httpx
import sys

from database import *
from send_discord import *
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from config import API_KEY_ENV, GAME_NAME_ENV, TAG_LINE_ENV

API_KEY =API_KEY_ENV

GAME_NAME = GAME_NAME_ENV
TAG_LINE = TAG_LINE_ENV

headers = {
    "X-Riot-Token": API_KEY
}

createdb()

#riotIDからpuuidをとる
account_url = f"https://asia.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{GAME_NAME}/{TAG_LINE}"
puuid_response = requests.get(account_url, headers=headers)
account_date = puuid_response.json()
print(account_date)
puuid = account_date["puuid"]
#updateing_lol_match初期値設定
match_url = f"https://asia.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?count={1}"
match_response = requests.get(match_url, headers=headers)
updateing_latest_match = match_response.json()
updateing_latest_match_str = updateing_latest_match[0]
# updateing_latest_match_str = "a"

timeout_setting = httpx.Timeout(20.0, connect=10.0)


async def fetch_lol_match():
    global updateing_latest_match_str, GAME_NAME, TAG_LINE
    async with httpx.AsyncClient(timeout=timeout_setting) as client:
        while True: 
            #puuidからmatchIDをとる
            match_url = f"https://asia.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?count={1}"
            match_response = await client.get(match_url, headers=headers)
            match_response_data = match_response.json()
            match_response_data_str = match_response_data[0]
            if (updateing_latest_match_str != match_response_data_str):
                # matchIDからmatch_bymatchをとる
                match_bymatch_url = f"https://asia.api.riotgames.com/lol/match/v5/matches/{match_response_data_str}"
                match_bymatch_response = await client.get(match_bymatch_url, headers=headers)
                match_bymatch_data = match_bymatch_response.json()
                # puuid達
                match_puuids = match_bymatch_data["metadata"]["participants"]
                

                match_bymatch_data_participant = match_bymatch_data["info"]["participants"]
                match_list_number = match_puuids.index(puuid)


                win = match_bymatch_data_participant[match_list_number]["win"]
                champion = match_bymatch_data_participant[match_list_number]["championName"]

                postdb(champion, win, GAME_NAME, TAG_LINE)

                send_discord()
                updateing_latest_match_str = match_response_data_str
            await asyncio.sleep(20)    


async def operation_confirmation():
    while True:
        print("Operation_keep_moving")

        await asyncio.sleep(60)


async def main():
    task1 = asyncio.create_task(fetch_lol_match())
    task2 = asyncio.create_task(operation_confirmation())
    await asyncio.gather(task1, task2)
        
asyncio.run(main())



import requests
import datetime
import asyncio
import httpx
import sys

from database import *
from send_discord import *
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from config import *
from components.get_puuid_from_riotID import get_puuid_from_riotID
from components.init_updateing_lol_match import init_updateing_lol_match

game_name = [GAME_NAME_ENV, GAME_NAME_ENV_1, GAME_NAME_ENV_2, GAME_NAME_ENV_3, GAME_NAME_ENV_4]
tag_line = [TAG_LINE_ENV, TAG_LINE_ENV_1, TAG_LINE_ENV_2, GAME_NAME_ENV_3, GAME_NAME_ENV_4]

createdb()

puuid_list = []
for number in range(5):
    puuid = get_puuid_from_riotID(number)
    puuid_list.append(puuid)

updateing_latest_match_list = []
for number in range(5):
    puuid_now = puuid_list[number]
    updateing_latest_match_str = init_updateing_lol_match(puuid_now)
    updateing_latest_match_list.append(updateing_latest_match_str)
# updateing_latest_match_str = "a"

timeout_setting = httpx.Timeout(20.0, connect=10.0)


async def fetch_lol_match():
    global updateing_latest_match_list, game_name, tag_line
    async with httpx.AsyncClient(timeout=timeout_setting) as client:
        while True: 
            for i in range(5):
                puuid = puuid_list[i]
                match_url = f"https://asia.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?count={1}"
                match_response = await client.get(match_url, headers=headers)
                match_response_data = match_response.json()
                match_response_data_str = match_response_data[0]
                if (updateing_latest_match_list[i] != match_response_data_str):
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

                    postdb(champion, win, game_name[i], tag_line[i])

                    send_discord()
                    updateing_latest_match_list[i] = match_response_data_str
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



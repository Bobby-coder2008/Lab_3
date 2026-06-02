import os
from steam_web_api import Steam

from config import STEAM_TOKEN

KEY = STEAM_TOKEN
steam = Steam(KEY)


data = steam.users.search_user('rrexx1337')

steam_id = data['player']['steamid']
player_name = data['player']['personaname']
profile_url = data['player']['profileurl']
avatar_url = data['player']['avatarfull']
contry_code = data['player']['loccountrycode']

print(f'стим ID: {steam_id}')
print(f'имя игрока: {player_name}')
print(f'URL профиля: {profile_url}')
print(f'URL аватара: {avatar_url}')
print(f'код страны: {contry_code}')
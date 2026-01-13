import os
import warnings
warnings.filterwarnings("ignore")
import requests
from dotenv import load_dotenv

load_dotenv(dotenv_path='keys.env')


SPOTIFY_CLIENT_ID = os.getenv('SPOTIFY_CLIENT_ID')
SPOTIFY_CLIENT_SECRET = os.getenv('SPOTIFY_CLIENT_SECRET')
SPOTIFY_SHOW_ID = os.getenv('SPOTIFY_SHOW_ID')
WEBHOOK_URL = os.getenv('DISCORD_WEBHOOK_URL')
LAST_EPISODE_FILE = 'latest_episode.txt'



def get_spotify_token(client_id, client_secret):
    response = requests.post(
        'https://accounts.spotify.com/api/token',
        data={'grant_type': 'client_credentials'},
        auth=(client_id, client_secret),)
    
    token = response.json().get('access_token')
    return token


def get_latest_episode(show_id, token):

    url = f'https://api.spotify.com/v1/shows/{show_id}/episodes?limit=5&market=SE'
    headers = {'Authorization':f'Bearer {token}'}

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()


    items = [e for e in data.get('items', []) if e is not None]

    if not items:
        return None

    latest_episode = items[0]

    if latest_episode is None:
        return None


    return {
        "id": latest_episode['id'],
        "name": latest_episode['name'],
        "url": latest_episode['external_urls']['spotify'],
        "date": latest_episode['release_date'],
    }

def read_last_episode_id():

    try:
        with open(LAST_EPISODE_FILE, 'r') as file:
            return file.read().strip()
    except FileNotFoundError:
        return None

def write_last_episode_id(episode_id):
    with open(LAST_EPISODE_FILE, 'w') as file:
        file.write(episode_id)


def send_discord_notification(webhook_url, episode):
    Notis = f"{episode['name']}"
    payload = {"content": Notis}
    r = requests.post(webhook_url, json=payload)
    r.raise_for_status()
    return r


def main():


    if(not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET or not SPOTIFY_SHOW_ID or not WEBHOOK_URL):
        print("Miljövariabler saknas. Kontrollera keys.env filen.")
        return
   
    token = get_spotify_token(SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET)
   
    latest_episode = get_latest_episode(SPOTIFY_SHOW_ID, token)

    if latest_episode is None:
        print("latest episode don't exist")
        return

    last_episode_id = read_last_episode_id()

    if latest_episode['id'] != last_episode_id:
        send_discord_notification(WEBHOOK_URL, latest_episode)
        write_last_episode_id(latest_episode['id'])

    else:
        print("No new episode")


if __name__ == "__main__":
    main()

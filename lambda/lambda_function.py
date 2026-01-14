import os
import requests
import boto3 #Used to interact with AWS services

# Enviroment variables
SPOTIFY_CLIENT_ID = os.getenv('SPOTIFY_CLIENT_ID')
SPOTIFY_CLIENT_SECRET = os.getenv('SPOTIFY_CLIENT_SECRET')
SPOTIFY_SHOW_ID = os.getenv('SPOTIFY_SHOW_ID')
WEBHOOK_URL = os.getenv('DISCORD_WEBHOOK_URL')

# Dynamodb setup
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("JREState") #Get reference to existing Table

def get_spotify_token(client_id, client_secret):

    # Auhenticate with spotify and return access token
    response = requests.post(
        'https://accounts.spotify.com/api/token',
        data={'grant_type': 'client_credentials'},
        auth=(client_id, client_secret),)
    
    token = response.json().get('access_token')
    return token

def get_latest_episode(show_id, token):

    # Fetch latest episode and return information
    url = f'https://api.spotify.com/v1/shows/{show_id}/episodes?limit=5'
    headers = {'Authorization':f'Bearer {token}'}

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()


    for episode in data.get("items", []):
        if episode is not None:
            return{
                "id": episode['id'],
                "name": episode['name'],
                "url": episode['external_urls']['spotify'],
                "date": episode['release_date'],
            }

    return None


def read_last_episode_id():

    # Read the latest episode from the database
    response = table.get_item( Key={"show_id": "jre"}) #primary key to database
    return response.get("Item", {}).get("latest_episode_id")

def write_last_episode_id(episode_id):

    # Write to database
    table.put_item(Item={"show_id": "jre","latest_episode_id": episode_id})


def send_discord_notification(webhook_url, episode):
    
    # Send discord notification with the episode title
    Notis = f"{episode['name']}"
    payload = {"content": Notis}
    r = requests.post(webhook_url, json=payload)
    r.raise_for_status()
    return r


def main():

    if(not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET or not SPOTIFY_SHOW_ID or not WEBHOOK_URL):
        raise RuntimeError("Missing enviroment keys in AWS Lambda")
   
    token = get_spotify_token(SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET)
   
    latest_episode = get_latest_episode(SPOTIFY_SHOW_ID, token)

    if latest_episode is None:
        print("latest episode don't exist")
        return

    last_episode_id = read_last_episode_id()

    if latest_episode['id'] != last_episode_id:
        write_last_episode_id(latest_episode['id'])
        send_discord_notification(WEBHOOK_URL, latest_episode)
        
    else:
        print("No new episode")


def lambda_handler(event, context):
    # AWS Lambda entry point
    main()

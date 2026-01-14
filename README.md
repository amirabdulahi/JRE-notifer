# Spotify Podcast Notifier

A serverless AWS Lambda service that monitors a Spotify podcast and sends a
Discord notification when a new episode is released.

## Overview
The function periodically checks the Spotify Web API for the latest podcast
episode. If a new episode is detected, a notification is sent to Discord.
DynamoDB is used to store state and prevent duplicate notifications.

---
## Technologies

- AWS Lambda
- EventBridge Scheduler
- DynamoDB
- Spotify Web API
- Discord Webhooks
- AWS IAM
- AWS CLI
- Python
  
---

## How It Works

1. EventBridge Scheduler triggers the Lambda function on a fixed interval
2. Checks the Spotify API for new podcast episodes
3. The latest podcast episode is fetched
4. The episode ID is compared with the value stored in DynamoDB
5. If the episode is new:
   - A Discord notification is sent
   - DynamoDB is updated
6. If not, the function exits without action
   
---
## Database

- Table: JREState
- Partition key: show_id
- Stored value: latest_episode_id
---

## Configuration

Secrets are handled using environment variables:

- SPOTIFY_CLIENT_ID
- SPOTIFY_CLIENT_SECRET
- SPOTIFY_SHOW_ID
- DISCORD_WEBHOOK_URL

## Deployment

The Lambda function is deployed using a small shell script and the AWS CLI:
./deploy.sh

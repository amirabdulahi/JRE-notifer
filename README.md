# Spotify Podcast Notifier

A small serverless service that checks Joe Rogan's podcast for new episodes
and sends a notification to Discord when a new episode is released.

The project started as a small personal experiment, combining an interest in the podcast
with learning APIs and basic state handling in AWS.

---
## Overview

The application periodically checks the Spotify Web API for the latest episodes of the podcast. If a new episode is detected, a notification is sent to a Discord channel. To avoid duplicate notifications, the latest processed episode is stored in DynamoDB.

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

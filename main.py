from dotenv import load_dotenv
from pathlib import Path
import os

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

# Read tokens
bot_token = os.environ.get("SLACK_BOT_TOKEN")
app_token = os.environ.get("SLACK_APP_TOKEN")

if not bot_token or not app_token:
    raise ValueError("Missing SLACK_BOT_TOKEN and/or SLACK_APP_TOKEN")

app = App(token=bot_token)

@app.event("app_mention")
def handle_hello(body, say, client):
    event = body["event"]
    thread_ts = event.get("thread_ts", event["ts"])

    say(text="Processing.....", thread_ts=thread_ts)

if __name__ == "__main__":
    handler = SocketModeHandler(app, app_token)
    handler.start()
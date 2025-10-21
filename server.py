from flask import Flask
import threading
import asyncio
import nest_asyncio
from main import start_bot

app = Flask(__name__)

@app.route('/')
def home():
    return "🤖 Bot is running on Render!"

def run_bot():
    nest_asyncio.apply()
    asyncio.run(start_bot())

if __name__ == "__main__":
    threading.Thread(target=run_bot).start()
    app.run(host="0.0.0.0", port=10000)

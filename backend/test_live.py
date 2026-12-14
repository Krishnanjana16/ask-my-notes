
import asyncio
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(
        api_version="v1beta"
    )
)

async def main():
    print("Testing Gemini Live connection...")

    async with client.aio.live.connect(
        model="gemini-3.8-live"
    ) as session:
        print("Gemini Live connected successfully!")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print("Connection failed:")
        print(type(e).__name__, e)

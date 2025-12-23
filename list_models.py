import os
import httpx
import asyncio
from dotenv import load_dotenv

load_dotenv("d:/AI/trade_opportunities_app/.env")

KEY = os.getenv("GEMINI_API_KEY")

async def list_models():
    url = "https://generativelanguage.googleapis.com/v1beta/models"
    params = {"key": KEY}
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, params=params)
        print(f"Status: {resp.status_code}")
        if resp.status_code == 200:
            models = resp.json().get('models', [])
            for m in models:
                if 'generateContent' in m.get('supportedGenerationMethods', []):
                    print(f"Name: {m['name']}")
        else:
            print(resp.text)

if __name__ == "__main__":
    asyncio.run(list_models())

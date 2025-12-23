import os
import httpx
from ddgs import DDGS
from typing import List, Dict

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

class MarketAnalyzer:
    def __init__(self):
        self.ddgs = DDGS()

    def search_market_data(self, sector: str) -> List[Dict]:
        query = f"latest market analysis trade opportunities {sector} sector India 2024"
        try:
            # DDGS is synchronous, but fast enough for now. 
            # ideally this should also be async or run in a thread executor if blocking
            return list(self.ddgs.text(query, max_results=5))
        except Exception as e:
            print(f"Search error: {e}")
            return []

    async def generate_report(self, sector: str, search_data: List[Dict]) -> str:
        if not GEMINI_API_KEY:
            return "Error: GEMINI_API_KEY not set. Please check your .env file."

        if not search_data:
            return "No market data available to generate a report."

        context = "\n".join(
            f"- {r.get('title', '')}: {r.get('body', '')}"
            for r in search_data
        )

        prompt = f"""
You are an expert trade analyst. Generate a detailed market analysis report for the "{sector}" sector in India.

Context:
{context}

Return the report in Markdown with:
- Executive Summary
- Key Trends
- Trade Opportunities
- Regulatory Environment
- Risk Factors
- Conclusion
"""

        url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
        headers = {"Content-Type": "application/json"}
        params = {"key": GEMINI_API_KEY}

        payload = {
            "contents": [{"parts": [{"text": prompt}]}]
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    url,
                    headers=headers,
                    params=params,
                    json=payload,
                    timeout=60.0
                )
                response.raise_for_status()
                return response.json()["candidates"][0]["content"]["parts"][0]["text"]
            except httpx.HTTPStatusError as e:
                return f"Error communicating with Gemini API: {e.response.status_code} - {e.response.text}"
            except Exception as e:
                return f"An unexpected error occurred: {str(e)}"


# ✅ EXPORT THIS
analyzer = MarketAnalyzer()

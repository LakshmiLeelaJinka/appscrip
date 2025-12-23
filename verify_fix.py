import asyncio
import httpx
import os
from dotenv import load_dotenv

load_dotenv("d:/AI/trade_opportunities_app/.env")

API_KEY = os.getenv("GEMINI_API_KEY")

async def test_endpoint():
    print(f"Testing with API Key present: {bool(API_KEY)}")
    if not API_KEY:
        print("WARNING: GEMINI_API_KEY is not set in .env")

    # We can't easily run the whole app here without uvicorn, 
    # but we can test the function directly if we want, OR better:
    # prompt the user to start the server. 
    # actually, I can try to import the analyzer and run it directly.
    
    try:
        from app.services.market_analyzer import analyzer
        print("Searching market data...")
        data = analyzer.search_market_data("Solar Energy")
        print(f"Found {len(data)} results.")
        
        print("Generating report...")
        report = await analyzer.generate_report("Solar Energy", data)
        
        if "Error" in report:
            raise Exception(f"Report generation failed with message: {report}")
            
        print("Report generated successfully!")
        print(report[:200] + "...")
    except Exception as e:
        print(f"Test failed: {e}")
        import sys
        sys.exit(1)

if __name__ == "__main__":
    import sys
    sys.path.append("d:/AI/trade_opportunities_app")
    asyncio.run(test_endpoint())

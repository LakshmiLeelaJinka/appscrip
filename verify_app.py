import requests
import sys

BASE_URL = "http://localhost:8000"

def test_api():
    print(f"Testing API at {BASE_URL}...")
    
    # 1. Test Static Connectivity
    try:
        r = requests.get(BASE_URL)
        if r.status_code == 200 and "Trade Opportunities Analyzer" in r.text:
            print("[PASS] Static frontend served.")
        else:
            print(f"[FAIL] Static frontend check. Status: {r.status_code}")
    except requests.exceptions.ConnectionError:
        print("[FAIL] Could not connect to server. Is it running?")
        return

    # 2. Test Token Generation
    try:
        r = requests.post(f"{BASE_URL}/api/v1/token")
        if r.status_code == 200:
            token = r.json().get("access_token")
            if token:
                print("[PASS] Token generation successful.")
                print(f"       Token: {token[:15]}...")
                return token
            else:
                print("[FAIL] Token missing in response.")
        else:
            print(f"[FAIL] Token endpoint returned {r.status_code}")
    except Exception as e:
        print(f"[FAIL] Token test error: {e}")
        
    return None

if __name__ == "__main__":
    token = test_api()
    if token:
        print("\nReady for manual sector analysis test.")
        print("Note: Actual analysis requires GEMINI_API_KEY.")

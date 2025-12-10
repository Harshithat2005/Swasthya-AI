import requests
import time

def test_welcome_and_response():
    # 1. Simulate frontend fetching history for welcome message
    email = "harsha123@gmail.com"
    history_url = f"http://127.0.0.1:5000/api/history/{email}"
    
    print(f"Fetching history for {email}...")
    try:
        res = requests.get(history_url)
        if res.status_code == 200:
            data = res.json()
            if data.get("success") and data.get("records"):
                last_rec = data["records"][0]
                print("\n--- Last Recommendation (Frontend will use this) ---")
                print(f"Condition: {last_rec.get('condition')}")
                print(f"Yoga: {last_rec.get('yogapose')}")
                print("--------------------------------------------------\n")
            else:
                print("No history found.")
        else:
            print(f"Error fetching history: {res.status_code}")
    except Exception as e:
        print(f"History fetch failed: {e}")

    # 2. Test Chatbot Response Length
    chat_url = "http://127.0.0.1:5000/api/chatbot"
    payload = {
        "message": "I tried the yoga pose, it helped a little.",
        "email": email
    }
    
    print(f"Sending chat message...")
    try:
        response = requests.post(chat_url, json=payload)
        if response.status_code == 200:
            data = response.json()
            reply = data.get("response", "")
            print("\n--- Chatbot Response ---")
            try:
                print(reply)
            except UnicodeEncodeError:
                print(reply.encode('utf-8'))
            print("------------------------")
            
            # Verify length
            lines = reply.split('\n')
            non_empty_lines = [l for l in lines if l.strip()]
            print(f"\nResponse Lines: {len(non_empty_lines)}")
            if len(non_empty_lines) <= 3: # Allow slight margin
                print("✅ Response is short.")
            else:
                print("❌ Response might be too long.")
                
        else:
            print(f"Error: {response.status_code}")
    except Exception as e:
        print(f"Chat request failed: {e}")

if __name__ == "__main__":
    test_welcome_and_response()

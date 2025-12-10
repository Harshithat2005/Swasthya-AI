import requests
import time
import sys

def test_chatbot():
    url = "http://127.0.0.1:5000/api/chatbot"
    payload = {
        "message": "Hi, I am back. I was feeling a bit down.",
        "email": "harsha123@gmail.com"
    }
    
    print(f"Sending request to {url}...")
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            data = response.json()
            print("\n--- Chatbot Response ---")
            try:
                print(data.get("response"))
            except UnicodeEncodeError:
                print(data.get("response").encode('utf-8'))
            print("------------------------\n")
        else:
            print(f"Error: {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"Connection failed: {e}")

if __name__ == "__main__":
    # Wait a bit for server to start if running immediately after
    time.sleep(2)
    test_chatbot()

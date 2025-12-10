import requests
import json

BASE_URL = "http://127.0.0.1:5001/api"

def print_result(test_name, success, message=""):
    icon = "[PASS]" if success else "[FAIL]"
    print(f"{icon} {test_name}: {message}")

def test_chatbot_language(lang_code, lang_name, expected_snippet=None):
    """Test chatbot response in specific language"""
    print(f"Testing {lang_name} ({lang_code})...")
    payload = {
        "message": "Hello, how are you?",
        "email": "test_auth_check@gmail.com", # Use existing user if possible
        "conversation_history": [],
        "language": lang_code
    }
    
    try:
        res = requests.post(f"{BASE_URL}/chatbot", json=payload)
        if res.status_code == 200:
            data = res.json()
            if data.get("success"):
                response_text = data.get("response", "")
                print(f"Response ({lang_name}): {response_text}")
                # We can't easily assert language without an NLP model, but we can check if it returns success.
                # And maybe check for known characters if we were strict (e.g. Hindi chars).
                print_result(f"Chatbot {lang_name}", True)
            else:
                print_result(f"Chatbot {lang_name}", False, f"API Error: {data.get('error')}")
        else:
             print_result(f"Chatbot {lang_name}", False, f"HTTP {res.status_code}")
    except Exception as e:
        print_result(f"Chatbot {lang_name}", False, str(e))

if __name__ == "__main__":
    print("--- Starting i18n Verification ---")
    try:
        # Simple health check
        requests.get(f"{BASE_URL.replace('/api', '/')}")
    except:
        print("[FAIL] Server not running. Please start app.py")
        exit(1)

    # Test English
    test_chatbot_language("en", "English")
    # Test Hindi
    test_chatbot_language("hi", "Hindi")
    # Test Telugu
    test_chatbot_language("te", "Telugu")
    # Test Kannada
    test_chatbot_language("kn", "Kannada")

    print("--- Verification Complete ---")

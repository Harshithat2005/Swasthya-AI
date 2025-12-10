from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["wellness_ai"]
recs_col = db["recommendations"]
users_col = db["users"]

# Find a user who has recommendations
rec = recs_col.find_one()
if rec:
    print(f"Found user with recommendations: {rec['email']}")
    print(f"Latest Condition: {rec['condition']}")
    print(f"Severity: {rec['severity']}")
else:
    print("No recommendations found. Creating a dummy one for testing.")
    # Create a dummy user and recommendation if needed
    email = "test_chat@example.com"
    users_col.update_one(
        {"email": email}, 
        {"$set": {"name": "Test User", "age": 30, "gender": "male", "conditions": []}}, 
        upsert=True
    )
    recs_col.insert_one({
        "email": email,
        "condition": "Back Pain",
        "severity": "Moderate",
        "yogapose": "Cobra Pose",
        "exercise": "Stretching",
        "ayurveda_tip": "Ginger Tea",
        "created_at": "2025-11-27T10:00:00"
    })
    print(f"Created test user: {email}")

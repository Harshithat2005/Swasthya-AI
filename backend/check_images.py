import os
import pandas as pd
import json
from ml.ml_recommender import MLRecommender

def check_images():
    images_dir = os.path.join(os.path.dirname(__file__), "../frontend/images")
    existing_images = set(os.listdir(images_dir))
    
    print(f"Found {len(existing_images)} images in {images_dir}")
    
    missing_images = set()
    
    # Check ML Recommender
    print("\n--- Checking ML Recommender Mappings ---")
    try:
        ml = MLRecommender(models_dir=os.path.join(os.path.dirname(__file__), "models"))
        mappings = ml.recommendation_mappings
        
        for category, subcats in mappings.items():
            for subcat, images in subcats.items():
                for img in images:
                    if img not in existing_images:
                        print(f"Missing in ML ({category}/{subcat}): {img}")
                        missing_images.add(img)
    except Exception as e:
        print(f"Error checking ML recommender: {e}")

    # Check Excel Dataset
    print("\n--- Checking Excel Dataset ---")
    try:
        df = pd.read_excel(os.path.join(os.path.dirname(__file__), "ai_wellness_data.xlsx"))
        df.columns = [c.strip().lower() for c in df.columns]
        
        for col in ["yogaposes", "exercise", "ayurveda_tips"]:
            if col in df.columns:
                for item in df[col].unique():
                    # Assuming item might be a filename or just a name
                    # The code in app.py suggests it expects filenames in the excel too?
                    # Let's check if they look like filenames
                    item_str = str(item).strip()
                    if item_str.endswith('.jpg') or item_str.endswith('.png'):
                         if item_str not in existing_images:
                            print(f"Missing in Excel ({col}): {item_str}")
                            missing_images.add(item_str)
                    else:
                        # If it's not a filename, maybe it's mapped? 
                        # But app.py line 286 says: rec.get("yogapose", ...)
                        # And recommender.py line 32 says: "yogapose": row["yogaposes"]
                        # So the excel MUST contain filenames or the code is wrong.
                        print(f"Warning: Item in Excel ({col}) is not a filename: {item_str}")
                        
    except Exception as e:
        print(f"Error checking Excel dataset: {e}")

    print("\n--- Summary ---")
    print(f"Total missing images found: {len(missing_images)}")
    for img in missing_images:
        print(f"- {img}")

if __name__ == "__main__":
    check_images()

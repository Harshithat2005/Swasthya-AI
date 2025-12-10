import os
import sys
from ml.ml_recommender import MLRecommender

def verify_fixes():
    print("Verifying image references in ML Recommender...")
    
    # Setup paths
    base_dir = os.path.dirname(__file__)
    images_dir = os.path.join(base_dir, "../frontend/images")
    models_dir = os.path.join(base_dir, "models")
    
    # Get existing images
    existing_images = set(os.listdir(images_dir))
    print(f"Found {len(existing_images)} images in {images_dir}")
    
    # Initialize ML Recommender
    try:
        ml = MLRecommender(models_dir=models_dir)
        mappings = ml.recommendation_mappings
        
        missing_count = 0
        total_checked = 0
        
        for category, subcats in mappings.items():
            for subcat, images in subcats.items():
                for img in images:
                    total_checked += 1
                    if img not in existing_images:
                        print(f"❌ Missing: {img} (in {category}/{subcat})")
                        missing_count += 1
                    else:
                        # print(f"✅ Found: {img}")
                        pass
                        
        if missing_count == 0:
            print(f"\n✅ SUCCESS: All {total_checked} image references in ML Recommender exist!")
        else:
            print(f"\n❌ FAILURE: Found {missing_count} missing images out of {total_checked} checked.")
            
    except Exception as e:
        print(f"Error initializing ML Recommender: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    verify_fixes()

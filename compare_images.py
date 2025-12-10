import csv
import os

# Read the dataset file
dataset_file = r'c:\Users\harsh\OneDrive\Desktop\wellness-app\backend\datasets\ai_wellness_data.csv'
images_folder = r'c:\Users\harsh\OneDrive\Desktop\wellness-app\frontend\images'

# Extract image names from dataset
dataset_images = set()

with open(dataset_file, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Extract image names from yoga_pose, exercise, and ayurveda_tip columns
        if 'yoga_pose' in row and row['yoga_pose']:
            dataset_images.add(row['yoga_pose'])
        if 'exercise' in row and row['exercise']:
            dataset_images.add(row['exercise'])
        if 'ayurveda_tip' in row and row['ayurveda_tip']:
            dataset_images.add(row['ayurveda_tip'])

# Get images in the folder
folder_images = set(os.listdir(images_folder))

# Find images in dataset but not in folder
missing_images = dataset_images - folder_images

print(f"Total unique images referenced in dataset: {len(dataset_images)}")
print(f"Total images in folder: {len(folder_images)}")
print(f"Images in dataset but NOT in folder: {len(missing_images)}\n")

if missing_images:
    print("Missing images:")
    for img in sorted(missing_images):
        print(f"  - {img}")
else:
    print("All images referenced in the dataset are present in the images folder!")

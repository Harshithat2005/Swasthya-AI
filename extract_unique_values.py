
import pandas as pd
import os

# Load dataset
data_path = os.path.join(os.getcwd(), 'backend', 'datasets', 'ai_wellness_data_v2.csv')
df = pd.read_csv(data_path)

# Normalize column names
df.columns = [c.strip().lower() for c in df.columns]

# Get unique values
unique_yoga = sorted(df['yoga_pose'].dropna().unique().tolist())
unique_exercise = sorted(df['exercise'].dropna().unique().tolist())
unique_ayurveda = sorted(df['ayurveda_tip'].dropna().unique().tolist())

print("UNIQUE YOGA POSES:")
for x in unique_yoga: print(f"- {x}")

print("\nUNIQUE EXERCISES:")
for x in unique_exercise: print(f"- {x}")

print("\nUNIQUE AYURVEDA TIPS:")
for x in unique_ayurveda: print(f"- {x}")

# fetch_met_data.py - Simple version for beginners
import requests
import json
import time
import pandas as pd
from pathlib import Path
import os

# Create folders if they don't exist
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

print("=" * 50)
print("MET MUSEUM API DOWNLOADER")
print("=" * 50)

# Step 1: Search for objects
search_term = "flowers"  # You can change this!
print(f"\n🔍 Searching for: '{search_term}'")

# Search endpoint
search_url = "https://collectionapi.metmuseum.org/public/collection/v1/search"
params = {
    "q": search_term,
    "hasImages": True  # Only get objects with images
}

response = requests.get(search_url, params=params)
data = response.json()

# Get object IDs
object_ids = data.get("objectIDs", [])[:20]  # Start with just 20 objects
print(f"✅ Found {len(object_ids)} objects (limited to first 20)")

# Step 2: Download details for each object
print(f"\n📥 Downloading object details...")
artworks = []

for i, obj_id in enumerate(object_ids):
    print(f"  Downloading {i+1}/{len(object_ids)}: Object {obj_id}")
    
    # Get object details
    detail_url = f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{obj_id}"
    detail_response = requests.get(detail_url)
    
    if detail_response.status_code == 200:
        artwork = detail_response.json()
        artworks.append(artwork)
    
    # Be nice to the API - don't request too fast
    time.sleep(0.5)

print(f"\n✅ Downloaded {len(artworks)} artworks")

# Step 3: Save raw data
raw_file = "data/raw/met_objects.json"
with open(raw_file, "w") as f:
    json.dump(artworks, f, indent=2)
print(f"💾 Saved raw data to: {raw_file}")

# Step 4: Create a simple DataFrame
print(f"\n📊 Creating analysis file...")

# Convert to DataFrame
df = pd.DataFrame(artworks)

# Keep only the columns we care about
keep_cols = []
for col in ["title", "artistDisplayName", "objectDate", "department", "classification", "medium"]:
    if col in df.columns:
        keep_cols.append(col)

df_simple = df[keep_cols].copy()

# Add ID column
df_simple["id"] = range(len(df_simple))

# Save to CSV
csv_file = "data/processed/met_artworks.csv"
df_simple.to_csv(csv_file, index=False)
print(f"💾 Saved processed data to: {csv_file}")

print(f"\n✅ DONE!")
print(f"\n📁 Your files are in:")
print(f"   - Raw JSON: {raw_file}")
print(f"   - Processed CSV: {csv_file}")

# Show a preview
print(f"\n📋 Preview of your data:")
print(df_simple.head())
print(f"\n📊 Columns available:", list(df_simple.columns))

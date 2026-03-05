import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import json
import time
import re
from scipy import stats
import os

# Create directories
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)
os.makedirs("figures", exist_ok=True)
os.makedirs("tables", exist_ok=True)

print("=" * 60)
print("MET MUSEUM API - HAPPINESS ANALYSIS")
print("=" * 60)

# Load existing data
if os.path.exists("data/processed/met_artworks.csv"):
    print("\n📂 Loading existing data...")
    df = pd.read_csv("data/processed/met_artworks.csv")
    print(f"✅ Loaded {len(df)} artworks")
else:
    print("\n📥 Downloading fresh data from Met API...")
    
    # Search for artworks
    search_url = "https://collectionapi.metmuseum.org/public/collection/v1/search"
    params = {
        "q": "painting",
        "hasImages": True,
        "isHighlight": True
    }
    
    response = requests.get(search_url, params=params)
    data = response.json()
    object_ids = data.get("objectIDs", [])[:50]
    
    artworks = []
    for i, obj_id in enumerate(object_ids):
        print(f"   Downloading {i+1}/{len(object_ids)}: {obj_id}")
        detail_url = f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{obj_id}"
        detail_response = requests.get(detail_url)
        
        if detail_response.status_code == 200:
            artworks.append(detail_response.json())
        
        time.sleep(0.2)
    
    df = pd.DataFrame(artworks)
    print(f"✅ Downloaded {len(df)} artworks")

# Keep relevant columns
keep_cols = ['title', 'objectDate', 'department', 'classification', 
             'culture', 'period', 'artistDisplayName']
existing_cols = [col for col in keep_cols if col in df.columns]
df = df[existing_cols].copy()

# Remove rows with missing titles
df = df.dropna(subset=['title'])
print(f"\n📊 Dataset: {len(df)} artworks with titles")

# Happiness dictionary
happiness_dict = {
    'love': 8.5, 'happy': 8.2, 'joy': 8.1, 'beautiful': 8.0, 
    'flower': 7.6, 'garden': 7.5, 'sun': 7.7, 'peace': 7.5,
    'death': 2.1, 'war': 2.5, 'sad': 2.5, 'dark': 3.2,
    'night': 4.0, 'storm': 4.2, 'sorrow': 2.3, 'battle': 2.8,
    'angel': 7.3, 'heaven': 7.4, 'paradise': 7.8, 'spring': 7.0,
    'blue': 6.5, 'red': 6.3, 'portrait': 6.0, 'landscape': 6.2
}

def get_happiness_score(title):
    """Calculate happiness score for a title"""
    if pd.isna(title):
        return np.nan
    
    words = re.findall(r'\b[a-z]+\b', str(title).lower())
    scores = [happiness_dict[w] for w in words if w in happiness_dict]
    
    if len(scores) == 0:
        return np.nan
    
    return np.mean(scores)

# Calculate happiness scores
print("\n😊 Calculating happiness scores...")
df['happiness_score'] = df['title'].apply(get_happiness_score)
df_clean = df.dropna(subset=['happiness_score']).copy()

print(f"✅ Analyzed {len(df_clean)} artworks with happiness scores")
print(f"\n📊 Happiness score summary:")
print(f"   Mean: {df_clean['happiness_score'].mean():.2f}")
print(f"   Median: {df_clean['happiness_score'].median():.2f}")
print(f"   Std: {df_clean['happiness_score'].std():.2f}")

# Analysis by department
print("\n🏛️  Analysis by department:")
dept_stats = df_clean.groupby('department')['happiness_score'].agg(['mean', 'count', 'std'])
dept_stats = dept_stats[dept_stats['count'] >= 2].sort_values('mean', ascending=False)
print(dept_stats.head(10))

# Create visualizations
print("\n🎨 Creating visualizations...")

plt.figure(figsize=(10, 6))
plt.hist(df_clean['happiness_score'], bins=15, edgecolor='black', alpha=0.7)
plt.axvline(df_clean['happiness_score'].mean(), color='red', linestyle='--', 
            label=f"Mean: {df_clean['happiness_score'].mean():.2f}")
plt.xlabel('Happiness Score')
plt.ylabel('Number of Artworks')
plt.title('Distribution of Happiness Scores in Met Artwork Titles')
plt.legend()
plt.savefig('figures/happiness_distribution.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: figures/happiness_distribution.png")

# Save results
df_clean.to_csv("data/processed/met_with_happiness.csv", index=False)
dept_stats.to_csv("tables/department_stats.csv")

print("\n🎨 Top 5 Happiest Titles:")
happiest = df_clean.nlargest(5, 'happiness_score')[['title', 'happiness_score']]
for _, row in happiest.iterrows():
    print(f"   {row['happiness_score']:.2f} - {row['title'][:50]}...")

print("\n😔 Top 5 Least Happy Titles:")
saddest = df_clean.nsmallest(5, 'happiness_score')[['title', 'happiness_score']]
for _, row in saddest.iterrows():
    print(f"   {row['happiness_score']:.2f} - {row['title'][:50]}...")

print("\n✅ Analysis complete!")

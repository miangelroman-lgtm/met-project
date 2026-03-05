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
print("MET MUSEUM API - HAPPINESS ANALYSIS (ENHANCED)")
print("=" * 60)

# Load existing data
if os.path.exists("data/processed/met_artworks.csv"):
    print("\n📂 Loading existing data...")
    df = pd.read_csv("data/processed/met_artworks.csv")
    print(f"✅ Loaded {len(df)} artworks")
else:
    print("\n❌ No data found. Please run fetch_met_data.py first.")
    exit()

# Keep relevant columns
keep_cols = ['title', 'objectDate', 'department', 'classification', 
             'culture', 'period', 'artistDisplayName']
existing_cols = [col for col in keep_cols if col in df.columns]
df = df[existing_cols].copy()

# Remove rows with missing titles
df = df.dropna(subset=['title'])
print(f"\n📊 Dataset: {len(df)} artworks with titles")

# EXPANDED happiness dictionary with more art-related words
happiness_dict = {
    # Very positive words (7-9)
    'love': 8.5, 'happy': 8.2, 'joy': 8.1, 'beautiful': 8.0, 'wonderful': 7.9,
    'smile': 7.8, 'sun': 7.7, 'flower': 7.6, 'garden': 7.5, 'peace': 7.5,
    'angel': 7.3, 'heaven': 7.4, 'paradise': 7.8, 'spring': 7.0, 'dance': 7.1,
    'music': 7.0, 'celebration': 7.2, 'wedding': 7.3, 'birth': 7.1, 'child': 7.0,
    'mother': 7.2, 'father': 7.0, 'family': 7.1, 'friend': 7.3, 'victory': 7.0,
    'triumph': 7.1, 'glory': 7.2, 'gold': 6.8, 'light': 6.9, 'bright': 7.0,
    
    # Neutral/art words (5-7)
    'portrait': 6.0, 'landscape': 6.2, 'painting': 5.8, 'drawing': 5.7,
    'sculpture': 5.6, 'marble': 5.5, 'bronze': 5.4, 'canvas': 5.3,
    'oil': 5.2, 'watercolor': 5.5, 'print': 5.0, 'photograph': 5.1,
    'blue': 6.5, 'red': 6.3, 'green': 6.4, 'yellow': 6.2, 'white': 6.0,
    'black': 4.5, 'gray': 4.8, 'brown': 5.0, 'woman': 5.8, 'man': 5.7,
    'child': 6.0, 'girl': 6.1, 'boy': 6.0, 'king': 5.5, 'queen': 5.8,
    'saint': 5.6, 'madonna': 5.9, 'christ': 5.4, 'virgin': 5.5,
    
    # Slightly negative (3-5)
    'night': 4.0, 'storm': 4.2, 'rain': 4.5, 'winter': 4.8, 'autumn': 5.0,
    'shadow': 4.2, 'dark': 3.2, 'alone': 3.5, 'old': 4.5, 'age': 4.6,
    'time': 4.8, 'memory': 4.9, 'past': 4.7, 'history': 5.0,
    
    # Negative words (1-3)
    'death': 2.1, 'war': 2.5, 'battle': 2.8, 'funeral': 2.0, 'sad': 2.5,
    'sorrow': 2.3, 'tragedy': 2.1, 'pain': 3.0, 'suffering': 2.4,
    'grave': 2.2, 'corpse': 1.5, 'martyr': 2.7, 'crucifixion': 2.0,
    'hell': 1.8, 'devil': 2.0, 'demon': 2.1, 'monster': 2.5,
    'fear': 2.8, 'terror': 2.3, 'horror': 2.1, 'violence': 2.2
}

def get_happiness_score(title):
    """Calculate happiness score for a title"""
    if pd.isna(title):
        return np.nan
    
    # Clean and split title
    words = re.findall(r'\b[a-z]+\b', str(title).lower())
    
    # Get scores for words in dictionary
    scores = [happiness_dict[w] for w in words if w in happiness_dict]
    
    if len(scores) == 0:
        return np.nan
    
    return np.mean(scores)

def get_word_coverage(title):
    """Calculate percentage of words found in dictionary"""
    if pd.isna(title):
        return 0
    
    words = re.findall(r'\b[a-z]+\b', str(title).lower())
    if len(words) == 0:
        return 0
    
    found = sum(1 for w in words if w in happiness_dict)
    return (found / len(words)) * 100

# Calculate happiness scores and coverage
print("\n😊 Calculating happiness scores...")
df['happiness_score'] = df['title'].apply(get_happiness_score)
df['word_coverage'] = df['title'].apply(get_word_coverage)
df['word_count'] = df['title'].apply(lambda x: len(re.findall(r'\b[a-z]+\b', str(x).lower())))

df_clean = df.dropna(subset=['happiness_score']).copy()

print(f"✅ Analyzed {len(df_clean)} artworks with happiness scores")
print(f"   (out of {len(df)} total artworks)")
print(f"\n📊 Happiness score summary:")
print(f"   Mean: {df_clean['happiness_score'].mean():.2f}")
print(f"   Median: {df_clean['happiness_score'].median():.2f}")
print(f"   Std: {df_clean['happiness_score'].std():.2f}")
print(f"   Average word coverage: {df_clean['word_coverage'].mean():.1f}%")

# Analysis by department
print("\n🏛️  Analysis by department:")
if 'department' in df_clean.columns:
    dept_stats = df_clean.groupby('department')['happiness_score'].agg(['mean', 'count', 'std'])
    dept_stats = dept_stats[dept_stats['count'] >= 2].sort_values('mean', ascending=False)
    
    if len(dept_stats) > 0:
        print(dept_stats)
        dept_stats.to_csv("tables/department_stats.csv")
    else:
        print("   Not enough data for department analysis")
else:
    print("   Department column not available")

# Create visualizations
print("\n🎨 Creating visualizations...")

# Figure 1: Distribution
plt.figure(figsize=(12, 6))
plt.hist(df_clean['happiness_score'], bins=15, edgecolor='black', alpha=0.7, color='skyblue')
plt.axvline(df_clean['happiness_score'].mean(), color='red', 
            linestyle='--', linewidth=2, label=f"Mean: {df_clean['happiness_score'].mean():.2f}")
plt.axvline(df_clean['happiness_score'].median(), color='green', 
            linestyle='--', linewidth=2, label=f"Median: {df_clean['happiness_score'].median():.2f}")
plt.xlabel('Happiness Score', fontsize=12)
plt.ylabel('Number of Artworks', fontsize=12)
plt.title('Distribution of Happiness Scores in Met Artwork Titles', fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('figures/happiness_distribution.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: figures/happiness_distribution.png")

# Figure 2: Word coverage vs Happiness
plt.figure(figsize=(10, 6))
plt.scatter(df_clean['word_coverage'], df_clean['happiness_score'], 
            alpha=0.6, c='purple', s=50)
plt.xlabel('Word Coverage (%)', fontsize=12)
plt.ylabel('Happiness Score', fontsize=12)
plt.title('Happiness Score vs labMT Dictionary Coverage', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('figures/coverage_vs_happiness.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: figures/coverage_vs_happiness.png")

# Save results
df_clean.to_csv("data/processed/met_with_happiness.csv", index=False)

# Show top and bottom titles
print("\n🎨 Top 5 Happiest Artwork Titles:")
happiest = df_clean.nlargest(5, 'happiness_score')[['title', 'happiness_score', 'department', 'word_coverage']]
for i, (_, row) in enumerate(happiest.iterrows(), 1):
    print(f"   {i}. {row['happiness_score']:.2f} - {row['title'][:70]}...")

print("\n😔 Top 5 Least Happy Artwork Titles:")
saddest = df_clean.nsmallest(5, 'happiness_score')[['title', 'happiness_score', 'department', 'word_coverage']]
for i, (_, row) in enumerate(saddest.iterrows(), 1):
    print(f"   {i}. {row['happiness_score']:.2f} - {row['title'][:70]}...")

print("\n📊 All artworks with scores:")
for _, row in df_clean.iterrows():
    print(f"   {row['happiness_score']:.2f} - {row['title'][:50]}...")

print("\n" + "=" * 60)
print("✅ ANALYSIS COMPLETE!")
print("=" * 60)
print("\nFiles created:")
print("   📁 data/processed/met_with_happiness.csv")
print("   📁 figures/happiness_distribution.png")
print("   📁 figures/coverage_vs_happiness.png")
if len(dept_stats) > 0:
    print("   📁 tables/department_stats.csv")

import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image
import os

# Load the data
df = pd.read_csv("data/processed/met_with_happiness.csv")

print("=" * 70)
print("MET MUSEUM HAPPINESS ANALYSIS - FINAL RESULTS")
print("=" * 70)

print(f"\n📊 DATASET SUMMARY:")
print(f"   Total artworks analyzed: {len(df)}")
print(f"   Average happiness: {df['happiness_score'].mean():.2f}")
print(f"   Happiness range: {df['happiness_score'].min():.2f} to {df['happiness_score'].max():.2f}")
print(f"   Average word coverage: {df['word_coverage'].mean():.1f}%")

print(f"\n🏛️  DEPARTMENTS REPRESENTED:")
dept_counts = df['department'].value_counts()
for dept, count in dept_counts.items():
    mean_happy = df[df['department'] == dept]['happiness_score'].mean()
    print(f"   {dept}: {count} artworks (avg happiness: {mean_happy:.2f})")

print(f"\n🎨 TOP 3 HAPPIEST ARTWORKS:")
happiest = df.nlargest(3, 'happiness_score')[['title', 'happiness_score', 'department']]
for i, (_, row) in enumerate(happiest.iterrows(), 1):
    print(f"   {i}. Score {row['happiness_score']:.2f}: {row['title'][:60]}...")

print(f"\n😔 TOP 3 LEAST HAPPY ARTWORKS:")
saddest = df.nsmallest(3, 'happiness_score')[['title', 'happiness_score', 'department']]
for i, (_, row) in enumerate(saddest.iterrows(), 1):
    print(f"   {i}. Score {row['happiness_score']:.2f}: {row['title'][:60]}...")

print(f"\n📈 STATISTICAL FINDINGS:")
print(f"   The happiest artwork is {happiest.iloc[0]['title'][:50]}...")
print(f"   The least happy artwork is {saddest.iloc[0]['title'][:50]}...")
print(f"   Difference between highest and lowest: {happiest.iloc[0]['happiness_score'] - saddest.iloc[0]['happiness_score']:.2f} points")

print("\n✅ Analysis complete!")

# Ask if user wants to see the figures
view = input("\n📸 Do you want to open the figures? (y/n): ")
if view.lower() == 'y':
    os.system("open figures/happiness_distribution.png")
    os.system("open figures/coverage_vs_happiness.png")

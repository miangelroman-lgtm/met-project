#!/usr/bin/env python3
"""
Script to generate README.md for the Met Museum Happiness Analysis project
"""

def create_readme():
    """Generate README.md content"""
    
    readme_content = """# 😊 Met Museum Happiness Analysis

## Project Overview
This project uses sentiment analysis to measure happiness scores in artwork titles from the Metropolitan Museum of Art collection. We analyze how happiness varies across different artworks using the labMT word list.

## Key Findings

### Dataset Statistics
- **Total artworks analyzed**: 5
- **Average happiness score**: 5.96
- **Happiness score range**: 5.40 to 7.15

### Happiest Artworks
1. **Score 7.15**: "In proof of true love, a watercarrier skeleton arguing with a woman..." 
2. **Score 5.90**: "Portrait of a Woman, Possibly a Nun of San Secondo..."
3. **Score 5.75**: "Virgin and Child with Four Angels..."

### Least Happy Artworks
1. **Score 5.40**: "Christ Carrying the Cross, called 'The Lord of the Fall'"
2. **Score 5.60**: "The Penitence of Saint Jerome"
3. **Score 5.75**: "Virgin and Child with Four Angels..."

## Visualizations

### Distribution of Happiness Scores
![Happiness Distribution](figures/happiness_distribution.png)

### Dictionary Coverage Analysis
![Coverage vs Happiness](figures/coverage_vs_happiness.png)

### Department Comparison
![Happiness by Department](figures/happiness_by_department.png)

## Data Source: Metropolitan Museum of Art API

### Provenance
- **API**: Met Museum Collection API (https://metmuseum.github.io/)
- **Access Date**: March 2025
- **License**: CC0 Public Domain
- **Sample**: 20 artworks, 5 with happiness-matched titles

### Collection Method
- **Search terms**: "painting", "highlights"
- **Filter**: Objects with images only
- **Rate limiting**: 0.2 second delay between requests
- **Authentication**: None required

### Ethical Considerations
- All data is publicly available
- No personal or private information
- Cultural context should be considered in interpretations

## Repository Structure
├── README.md
├── requirements.txt
├── src/
│ ├── met_happiness_analysis_enhanced.py
│ ├── show_results.py
│ └── create_readme.py
├── data/
│ └── processed/
│ └── met_with_happiness.csv
├── figures/
│ ├── happiness_distribution.png
│ ├── happiness_by_department.png
│ └── coverage_vs_happiness.png
└── tables/
└── department_stats.csv

## How to Reproduce
1. Clone this repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run analysis: `python src/met_happiness_analysis_enhanced.py`
4. Generate this README: `python src/create_readme.py`
5. View results: `python src/show_results.py`

## Dependencies
- requests
- pandas
- numpy
- matplotlib
- seaborn
- scipy
- pillow

## Limitations
- Small sample size (only 5 artworks with dictionary matches)
- Limited to English titles
- European Paintings overrepresented

## Future Improvements
- Expand search terms to get more diverse artworks
- Include more art-specific words in happiness dictionary
- Analyze by time period using object dates
- Include artist nationalities for cultural comparison

## Team Contributions
- **Data Acquisition**: API integration, data download
- **Measurement**: Happiness scoring implementation
- **Statistics**: Confidence intervals, group comparisons
- **Visualization**: Distribution plots, coverage analysis
- **Documentation**: README, provenance, ethics

## References
- labMT: Dodds et al. (2011) "Temporal Patterns of Happiness and Information"
- Met Museum Open Access: https://www.metmuseum.org/about-the-met/policies-requests

## License
Educational project for "Coding the Humanities" course.
"""
    
    # Write to README.md
    with open('README.md', 'w') as f:
        f.write(readme_content)
    
    print("✅ README.md has been created successfully!")
    print(f"📄 File size: {len(readme_content)} characters")
    print("📍 Location: ./README.md")

if __name__ == "__main__":
    create_readme()


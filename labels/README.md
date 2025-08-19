# layered-district-labeling

# 📍 Neighborhood Analysis & Clustering System

This repository implements a comprehensive neighborhood analysis system for Berlin that combines multiple urban data sources to generate semantic labels and cluster neighborhoods based on their characteristics.

---

## 🗺️ Scope of Analysis

We are working with **Berlin neighborhoods (Stadtteile)** aggregated from the **12 official districts (Bezirke)**:

1. Mitte  
2. Friedrichshain-Kreuzberg  
3. Pankow  
4. Charlottenburg-Wilmersdorf  
5. Spandau  
6. Steglitz-Zehlendorf  
7. Tempelhof-Schöneberg  
8. Neukölln  
9. Treptow-Köpenick  
10. Marzahn-Hellersdorf  
11. Lichtenberg  
12. Reinickendorf

All analysis is performed at the neighborhood level within these districts using comprehensive Berlin urban data from 2020 onwards.

---

## 📊 Data Sources & Aggregations

The system processes and aggregates data from multiple sources:

### 🔗 Input Datasets
- **Crime Data**: Total cases, crime rates per 100k, severity weights
- **Green Spaces**: Park and green area coverage (sqm)
- **Healthcare**: Hospital count and bed availability
- **Land Prices**: Standard land values per sqm
- **Long-term Rental**: Rent prices, room counts, apartment sizes
- **Population**: Demographic statistics
- **Playgrounds**: Family-friendly infrastructure
- **Regional Statistics**: Population density, forest/water/agriculture coverage
- **Rental Statistics**: Median rent per m²
- **Short-term Rentals**: Airbnb/short-term rental density and ratings
- **Public Transport**: U-Bahn station accessibility

### 🧮 Aggregation Logic
Each neighborhood receives aggregated metrics:
- **Crime**: Sum of total cases, average crime rate and severity
- **Green Space**: Total green area coverage
- **Healthcare**: Hospital count and average bed capacity
- **Economic**: Average land values and rental prices
- **Demographics**: Population density and composition
- **Infrastructure**: Public transport and recreation accessibility

---

## 🏷️ Dynamic Hashtag System

### 🎯 Crime & Safety
- `#LowCrime`: Average crime rate < 3,000 per 100k
- `#HighCrime`: Average crime rate > 7,000 per 100k

### 🌳 Green Spaces & Environment
- **Maintenance Quality**:
  - `#well-maintained`: Above median maintenance score
  - `#needs-attention`: Below 70% of median maintenance score

- **Park Size**:
  - `#large-park`: Above median average park size

- **Space Availability**:
  - `#spacious`: Above median green space per capita
  - `#crowded`: Below 50% of median green space per capita

- **Quantity**:
  - `#many-parks`: Above median number of green spaces


### 💰 Housing & Economics
- `#Expensive`: Average rent > €1,500
- `#Affordable`: Average rent < €800

### 🚇 Transportation & Connectivity
- `#WellConnected`: More than 5 U-Bahn stations

### 🏨 Tourism & Short-term Rentals
- `#AirbnbHotspot`: More than 200 short-term rental listings

### 🏘️ Urban Density
- `#HighDensity`: Population density > 100 per hectare

### 👨‍👩‍👧‍👦 Family Life
- `#FamilyFriendly`: Total playground area > 5,000 sqm
- `#SpaciousHomes`: Average apartment size > 80 sqm

---

## 🤖 Machine Learning Pipeline

### 1️⃣ Data Processing
- Filters data to 2020+ for recent relevance
- Aggregates metrics by neighborhood
- Handles missing values through dropna()

### 2️⃣ Feature Engineering
- Standardizes all numerical features using StandardScaler
- Removes non-numeric columns (neighborhood names) from clustering

### 3️⃣ Clustering Algorithm
- **Algorithm**: K-Means clustering
- **Clusters**: 4 distinct neighborhood types
- **Random State**: 42 (for reproducibility)

### 4️⃣ Label Assignment
- Dynamic hashtag generation based on threshold rules
- Multi-label assignment (neighborhoods can have multiple tags)
- Combines rule-based labeling with unsupervised clustering

---

## 📈 Components Output Format

Each component segmentation function return the dictionary of similar structure:

```python
{
    'neighborhood': 'Mitte',
    'hashtags': ['#low-crime', '#expensive', '#well-connected', '#airbnb-hotspot']
}
```

## 📈 System Output Format
System should be able to save its complete results of all components into neighborhood_tags table with the following columns
- table_name
- neighborhood
- hashtags

---

## 🔍 Analysis Features

### 📊 Clustering Visualization
- Pair plot visualization of all features colored by cluster
- KDE (Kernel Density Estimation) plots for feature distributions
- Cluster relationship analysis

### 📋 Comprehensive Metrics
Each neighborhood is evaluated across:
- **Safety**: Crime rates and severity
- **Livability**: Green spaces and playgrounds
- **Affordability**: Rent and land prices
- **Connectivity**: Public transport access
- **Tourism Impact**: Short-term rental saturation
- **Urban Planning**: Population density and space utilization

---

## 🚀 Usage

The system automatically:
1. Processes and cleans multiple data sources
2. Performs neighborhood-level aggregations
3. Applies machine learning clustering
4. Generates semantic hashtags
5. Creates visualizations for analysis

Perfect for urban planning, real estate analysis, and neighborhood recommendation systems.

---

## 🔧 Technical Stack

- **Data Processing**: Pandas aggregation and merging
- **Machine Learning**: Scikit-learn (KMeans, StandardScaler)
- **Visualization**: Seaborn pair plots
- **Time Scope**: 2020+ data for current relevance

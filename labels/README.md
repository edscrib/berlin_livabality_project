# layered-district-labeling

# 📍 District Labeling Logic

This folder defines and organizes the labeling logic used to assign semantic tags to urban districts in Berlin based on structured data.

---

## 🗺️ Scope of Analysis

We are working with the **12 official districts (Bezirke) of Berlin**:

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

All labeling, scoring, and clustering logic is calibrated for these districts using Berlin-specific urban data.

---

## 🧠 Label Groups

### 🟩 greenzones
- `#green`: District has above-average green space or park count.
- `#quiet`: Low population density and low crime.
- `#spacious`: Significantly below-average population density.

### 🥂 sociallife
- `#nightlife`: High concentration of bars or nightlife venues.
- `#student_area`: High percentage of student population.
- `#bar_hub`: Exceptionally high bar density.

### 💰 economy
- `#affordable`: Below-average rent and cost of living.
- `#upscale`: High rent and high income levels.
- `#middleclass`: Balanced rent and income within the average range.

### 🚇 mobility
- `#good_public_transport`: Excellent access to public transport.
- `#walkable`: High walkability score.
- `#commuter_zone`: Long average commute times.

### 🏡 lifestyle
- `#family_friendly`: High school presence and family-friendly demographics.
- `#historic`: Presence of historic sites or old architecture.

---

## 🧮 Label Logic

All label rules are **dynamic** unless otherwise stated, meaning they are computed regularly based on updated district data.

Each rule compares district metrics to city-wide averages or thresholds (e.g., mean, standard deviation).

Refer to `label_rules.py` for exact implementation.

---

## 📊 Scoring Framework

A **weighted scoring system** is used to complement the label logic and provide structured, quantitative evaluations of neighborhood features.

### 📍 Sub-Scores (0–100)

Each neighborhood is evaluated across multiple domains:

#### 🚇 Transportation Score
- Distance to nearest U-Bahn/S-Bahn
- Bus stop density
- Bike lane coverage
- Walkability index

#### 🎓 Education Score
- Primary/secondary school density
- School quality
- Distance to universities
- Availability of childcare

#### 🏥 Healthcare Score
- Hospital and clinic proximity
- Pharmacy access
- Emergency services

#### 🌳 Recreation Score
- Park area per capita
- Sports facilities
- Cultural and entertainment venues

#### 🛡️ Safety Score
- Crime rate (inverted)
- Street lighting
- Police proximity

#### 🏘️ Housing Affordability Score
- Rent-to-income ratios
- Housing diversity
- Short-term rental saturation

---

## 🧬 Clustering Strategy

To tailor recommendations and labeling to real users, districts are clustered based on amenity scores and demographic profiles.

### 👥 Target Demographic Profiles

| Group                | High Priority                                   | Medium Priority                        | Low Priority           |
|---------------------|--------------------------------------------------|----------------------------------------|------------------------|
| **Young Professionals (25–35)** | Transport, nightlife, co-working         | Healthcare, parks                      | Schools                |
| **Families with Children (30–50)** | Schools, parks, safety, healthcare       | Transport, family services             | Nightlife              |
| **Students (18–28)** | Transport, affordability, universities         | Recreation, food options               | Healthcare, schools    |
| **Seniors (65+)**    | Healthcare, safety, transport accessibility     | Parks, shopping                        | Nightlife, schools     |

### 📈 Scoring Example

```python
# Example scoring formula for families
family_score = (
    0.25 * education_score +
    0.20 * safety_score +
    0.15 * parks_score +
    0.15 * healthcare_score +
    0.15 * transport_score +
    0.10 * affordability_score
)


# 🏙️ District Labeling — Initial Label & Category Definition

**Parent Task:** Layered District Labeling — Define Labels & Build Rule Logic  
**Epic:** EPIC 2 — Data Foundation & Frontend Context  
**Branch:** `district-labeling-step1-SerhiiSotnichenko`  

---

## 🎯 Objectives
- Review district-related tables in the database.  
- Define initial **label categories** and **labels** for Berlin districts.  
- Map each label group to its data sources (tables).  
- Draft preliminary logic (parameters/thresholds) for future rule definitions.

---

## 📁 Database Overview
Main district-related tables reviewed:

`banks`, `bus_tram_stops`, `crime_statistics`, `districts`, `districts_pop_stat`,  
`hospitals`, `kindergartens`, `land_prices`, `long_term_listings`,  
`milieuschutz_protection_zones`, `parks`, `pharmacies`, `playgrounds`,  
`pools`, `regional_statistics`, `rent_stats_per_neighborhood`,  
`schools`, `short_term_listings`, `ubahn`, `universities`,  
`venues`, `vet_clinics`, `social_clubs_activities`, `post_offices`.

---

## 🌳 Category 1 — Green & Environment

| Label | Description | Main Tables | Preliminary Logic |
|--------|--------------|--------------|-------------------|
| `#green` | Districts with high park/playground density | `parks`, `playgrounds`, `districts` | `(num_parks + num_playgrounds) / area_km2 > avg_city` |
| `#quiet` | Few venues or transport stops (calm areas) | `bus_tram_stops`, `venues` | `(num_stops + num_venues) < 0.7 * avg_city` |
| `#family_friendly` | Family-oriented, many parks/playgrounds, few bars | `parks`, `playgrounds`, `venues` | `parks_per_km2 > avg AND bars_per_km2 < avg` |
| `#protected_zone` | Area under Milieuschutz protection | `milieuschutz_protection_zones` | binary flag (1 if within protection zone) |
| `#pet_friendly` | Districts that are comfortable for pet owners | `vet_clinics`, `parks`, `social_clubs_activities` | `(num_vet_clinics + num_parks_with_access) / population > city_avg`

---

## 🎭 Category 2 — Social Life & Culture

| Label | Description | Main Tables | Preliminary Logic |
|--------|--------------|--------------|-------------------|
| `#nightlife` | Active nightlife (bars, clubs, restaurants) | `venues`, `social_clubs_activities` | `num_nightlife_venues / km2 > avg` |
| `#cultural_spot` | Cultural venues (museums, galleries, clubs) | `venues`, `social_clubs_activities` | `num_cultural_places > avg` |
| `#sporty` | Sport-focused area | `pools`, `gyms`, `social_clubs_activities` | `num_pools + num_gyms + num_sport_clubs > avg` |
| `#student_life` | Student-oriented, close to universities | `universities`| `num_universities > avg_city` |
| `#creative_scene` | Concentration of coworking spaces, art studios | `venues`, `social_clubs_activities` | `num_creative_venues > avg_city` |
| `shopping` | Districts with a high density of shops, malls, and markets | `venues` | `num_shops_per_km² > avg_city` |

---

## 💼 Category 3 — Economy & Real Estate

| Label | Description | Main Tables | Preliminary Logic |
|--------|--------------|--------------|-------------------|
| `#affordable` | Low rent prices | `rent_stats_per_neighborhood`, `long_term_listings` | `avg_rent < avg_city_rent * 0.85` |
| `#expensive` | High rent or land price area | `land_prices`, `rent_stats_per_neighborhood` | `avg_land_price > avg_city_price * 1.3` |
| `#business_hub` | Dense with offices, banks, and postal services | `banks`, `post_offices`, `venues` | `num_banks + num_post_offices > avg` |
| `#touristic` | High short-term rental density | `short_term_listings` | `short_term_per_km2 > avg` |

---

## 🩺 Category 4 — Health & Education

| Label | Description | Main Tables | Preliminary Logic |
|--------|--------------|--------------|-------------------|
| `#healthy` | High number of health facilities | `hospitals`, `pharmacies`, `dental_offices`, `vet_clinics` | `sum_health_facilities > avg` |
| `#educated` | Strong presence of schools/universities | `universities`, `schools`, `kindergartens` | `education_points_per_km2 > avg` |
| `#child_friendly` | Many schools/kindergartens relative to children population | `schools`, `kindergartens`, `districts_pop_stat` | `num_children_facilities / population_under_14 > threshold` |

---

## 🚇 Category 5 — Mobility & Accessibility

| Label | Description | Main Tables | Preliminary Logic |
|--------|--------------|--------------|-------------------|
| `#connected` | Good public transport connectivity | `bus_tram_stops`, `ubahn` | `(num_stops + num_ubahn) / km² > avg` |
| `#walkable` | Short average distance to essential facilities | `venues`, `parks`, `bus_tram_stops` | `avg_distance_to_key_objects < 500m` |
| `#remote` | Low density of stops, far from U-Bahn | `bus_tram_stops`, `ubahn` | `(num_stops + num_ubahn) / km2 < avg * 0.5` |
| `#bike_friendly` | High availability of bike infrastructure | `venues` | `num_bike_related_venues / km² > avg_city_bike_density` |


---

## 📊 Note on Metric Logic & Methodology

 All metric formulas and threshold values defined in this document are preliminary and serve as conceptual examples for future analytical development. In later stages, metric logic may be refined using: z-scores, percentiles, based on median ± standard deviation, per km² or per population size ... etc.
 
---


## 🧩 Next Steps (Day 2 Preview)
- Aggregate and compute metrics per district.  
- Validate availability and completeness of required data.  
- Write SQL/Python transformations to assign each label.  
- Prepare `district_labels` structure

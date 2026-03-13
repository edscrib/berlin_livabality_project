# Neighborhood Labeling Proposal

## Context

The existing district labeling framework assigns semantic labels to Berlin districts based on aggregated metrics from the centralized feature table (`berlin_labels.district_features`) and normalization attributes (`berlin_labels.district_attributes`).

District labels are derived using rule-based logic such as scaled count thresholds, percentiles, and hierarchical rules (e.g., `#public_transport_hub`, `#active_nightlife`, `#full_spectrum_healthcare`).

While this approach works well for describing the **overall character of districts**, districts are often too large to represent the **local living experience** relevant for neighborhood discovery and recommendation.

Neighborhood labeling should therefore extend the current system by capturing **micro-scale spatial patterns** such as density, accessibility, and proximity to amenities.

---

# Proposal Summary

Neighborhood labeling should reuse the **same high-level categories** already defined for district labels to maintain consistency across the repository:

- Economy & Real Estate  
- Community & Lifestyle  
- Green & Environment  
- Mobility & Accessibility  
- Amenities & Services  

However, neighborhood labels should focus on **local characteristics within districts**, rather than duplicating district-level semantics.

Example:

| District Label | Neighborhood Label |
|---|---|
| `#active_nightlife` | `#nightlife_hotspot` |
| `#green_space` | `#park_access`, `#green_residential` |
| `#public_transport_hub` | `#well_connected_local`, `#transit_dense` |
| `#family_friendly` | `#family_services_access` |

Neighborhood labels therefore represent **micro-scale extensions of the district taxonomy**.

---

# Proposed Neighborhood Labels

## Community & Lifestyle

- `#nightlife_hotspot`
- `#late_night_cluster`
- `#cafe_cluster`
- `#restaurant_cluster`
- `#cultural_cluster`

## Green & Environment

- `#park_access`
- `#green_residential`
- `#quiet_residential`
- `#waterside_access`

## Mobility & Accessibility

- `#well_connected_local`
- `#transit_dense`
- `#bike_friendly_local`
- `#walkable`

## Amenities & Services

- `#healthcare_access`
- `#daily_errands_easy`
- `#family_services_access`

## Economy & Real Estate (optional)

If reliable neighborhood-level rent data becomes available:

- `#affordable_relative`
- `#upscale_relative`

---

# Preliminary Neighborhood Label Definitions

| Label | Category | Description | Possible Logic (Example) |
|------|---------|-------------|---------------------------|
| `#nightlife_hotspot` | Community & Lifestyle | Area with a high density of clubs, bars and late-night venues. | `(bars + clubs + late_venues) / km² > city_avg` |
| `#late_night_cluster` | Community & Lifestyle | Concentration of venues operating after 11pm. | `late_venues_density > threshold` |
| `#cafe_cluster` | Community & Lifestyle | Neighborhood with a high concentration of cafes relative to its size. | `cafes / km² > city_avg` |
| `#restaurant_cluster` | Community & Lifestyle | Neighborhood with a high concentration of restaurants. | `restaurants / km² > city_avg` |
| `#cultural_cluster` | Community & Lifestyle | High density of theaters, art venues, music venues or cultural spaces. | `(culture_places + art_places + music_places) / km² > threshold` |
| `#park_access` | Green & Environment | Residents have easy access to parks or green areas nearby. | `park within 300–500m` |
| `#green_residential` | Green & Environment | Residential area with strong green presence and low nightlife intensity. | `parks_density high AND nightlife_density low` |
| `#quiet_residential` | Green & Environment | Calm residential neighborhood with low nightlife activity. | `late_venue_density low` |
| `#waterside_access` | Green & Environment | Neighborhood located near lakes, rivers or canals. | `distance_to_water < 300m` |
| `#well_connected_local` | Mobility & Accessibility | Residents have convenient access to public transport nearby. | `distance_to_station < 400m AND transport_types ≥ 2` |
| `#transit_dense` | Mobility & Accessibility | High density of transport stops or stations in the neighborhood. | `transport_stops / km² > threshold` |
| `#bike_friendly_local` | Mobility & Accessibility | Neighborhood with strong cycling infrastructure. | `bike_lane_km / km² > city_avg` |
| `#walkable` | Mobility & Accessibility | Essential daily services reachable within walking distance. | `supermarket + pharmacy + transit within 500m` |
| `#healthcare_access` | Amenities & Services | Strong proximity to healthcare services. | `pharmacy OR doctor within 500m` |
| `#daily_errands_easy` | Amenities & Services | Easy access to everyday services such as supermarkets and banks. | `supermarket + pharmacy + bank nearby` |
| `#family_services_access` | Amenities & Services | Easy access to schools, playgrounds and kindergartens. | `school + playground + kindergarten within radius` |

The example logic illustrates possible implementations.  
Some metrics (e.g. density or proximity) would need to be derived from existing source tables using spatial queries.

---

# Logic Principles

Neighborhood labels should rely on spatial signals better suited to smaller areas.

Common approaches include:

### Density-based metrics

- Venues per km²
- Cafes per km²
- Bike lane km per km²

### Proximity-based metrics

- Park within 300–500 m
- Pharmacy within 500 m
- Public transport within walking distance

### Composite indicators

**`#walkable`**
```
supermarket + pharmacy + transit nearby
```

**`#family_services_access`**
```
kindergarten + school + playground access
```

**`#green_residential`**
```
green access combined with low nightlife density
```

---

# Suggested First Implementation Scope

To keep the first iteration manageable, the following labels are recommended for initial implementation:

- `#nightlife_hotspot`
- `#cafe_cluster`
- `#restaurant_cluster`
- `#park_access`
- `#quiet_residential`
- `#well_connected_local`
- `#bike_friendly_local`
- `#walkable`
- `#healthcare_access`
- `#family_services_access`

These labels are intuitive for users and can largely be derived from existing datasets.

---

# Implementation Considerations

A neighborhood-level feature layer similar to `district_features` will likely be required, for example:

`berlin_labels.neighborhood_features`

This table would aggregate counts of amenities and infrastructure per neighborhood (restaurants, cafes, transport stops, healthcare facilities, etc.).

Neighborhood labels could then be stored using a structure similar to the existing district labels:

`berlin_labels.neighborhood_labels`

| Column | Description |
|------|-------------|
| neighborhood_id | Neighborhood identifier |
| category | Label category |
| label | Assigned label |

Example:

| neighborhood_id | category | label |
|---|---|---|
| NK_001 | Community & Lifestyle | `#nightlife_hotspot` |
| NK_001 | Mobility & Accessibility | `#well_connected_local` |
| NK_001 | Green & Environment | `#park_access` |

This normalized structure allows multiple labels per neighborhood and avoids schema changes when new labels are introduced.

---

## Optional: Automation & Model-Assisted Labeling Ideas

In addition to rule-based labeling, several automation approaches could support neighborhood labeling.

**Spatial heuristics (PostGIS)**  
Many neighborhood labels could be generated using spatial queries on existing datasets.  
Examples include proximity-based metrics such as distance to parks, public transport stations, or healthcare services.

Example approaches:
- `ST_DWithin()` to detect amenities within walking distance
- density calculations such as venues per km²
- spatial joins between neighborhoods and amenity datasets

**Composite neighborhood scores**  
Multiple signals could be combined into composite indicators to simplify labeling.

Examples:
- `walkability_score` = supermarkets + pharmacies + transit access
- `green_score` = parks + natural areas + low nightlife density
- `family_score` = schools + playgrounds + kindergartens

These scores could then be translated into labels (e.g. `#walkable`, `#family_services_access`).

**Model-assisted clustering (future extension)**  
Unsupervised learning techniques such as clustering could be used to identify emergent neighborhood types based on multiple features.

Example workflow:
1. Aggregate neighborhood-level features
2. Normalize metrics (density, proximity)
3. Apply clustering (e.g. K-Means or hierarchical clustering)
4. Interpret clusters as neighborhood archetypes

This could complement rule-based labels and reveal patterns not captured by predefined heuristics.

---

# Expected Outcome

The neighborhood labeling layer will complement the existing district labeling framework by translating macro-scale district characteristics into **micro-scale neighborhood signals**.

This will support improved neighborhood discovery, filtering, and ranking for Berlin.
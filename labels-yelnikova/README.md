# District Labeling: Initial Labels and Data Sources

This document summarizes the results of the first work phase (`district-labeling-step1`) for district labeling. It defines the initial set of labels, their categories, and the data sources required for their definition.

## 1. Initial Set of Labels and Categories

Below is the agreed-upon set of labels, grouped into logical categories.

### #economy: 
#affordable, #upscale, #middleclass

### #sociallife:
#nightlife, #student_area, #foodie, #activities, #cultural_hub, #historic

### #greenzones:
#green, #quiet, #spacious, #waterside

### #mobility:
#public_transport_hub, #bus_tram_hub, #uban_hub, #commuter_zone, #bike_friendly, #car_friendly

### #amenities:
#healthcare, #sports_facilities, #daily_convenience, #highly_convenient, #commercial_hotspot

### #safety:
#safe, #dangerous

### #lifestyle:
#family_friendly, #pet_friendly

## 2. Data Sources and Dependencies

### 2.1. Tag-to-Table Dependency Diagram

To visualize the relationship between the labels and the required database tables, a dependency diagram has been created. It can be accessed at the link below.

**Link to the interactive diagram:** [Excalidraw Diagram](https://excalidraw.com/#json=S75YJUFXf8QmmC_XVX_oZ,OoFEaZREy-s-cAnhulkJZQ)  

### 2.2. Legend

* **Green:** Tables that are already in progress and can be used.
* **Red:** Tables that need to be created or integrated to define the corresponding labels.

### 2.3. Required Missing Tables

The list below shows the tables (marked in red on the diagram) that are required to implement the logic for certain labels:

* **`praxises`**: required for the `#healthcare` (presence of medical practices) and `#family_friendly` (presence of pediatricians) labels.
* **`parking`**: required for the `#car_friendly` label.
* **`bars`**, **`night_clubs`**: required for the `#nightlife` label.
* **`museums`**: required for the `#cultural_hub` label.

## 3. Preliminary Parameter Selection Ideas

## Methodology

### 1. Area Coefficient Calculation

To account for significant differences in the geographical size of the districts, a normalization coefficient was calculated.

1.  **Area Calculation**: The area of each district was calculated in square kilometers (km²) using its geospatial data.
2.  **Average Area**: The average area of all districts was determined.
3.  **Coefficient Assignment**: Each district was assigned an `area_coefficient` based on the following formula:

    $$
    \text{Coefficient}_{\text{district}} = \frac{\text{Area}_{\text{district}}}{\text{Area}_{\text{average}}}
    $$

This coefficient represents how much larger or smaller a district is compared to the average. It is used to create a scaled, fair threshold for evaluating metrics like the number of transport stops.

### 2. Transport Hub Tagging Logic

All tags discussed in this section (`#public_transport_hub`, `#bus_tram_hub`, `#uban_hub`) are part of the **Mobility** category in the overall tag taxonomy. A hierarchical logic was established to identify and assign these tags based on the quality of a district's public transport infrastructure.

1.  **Hub Identification Rule**: A district is considered a "hub" for a specific transport type if its total number of stops/stations exceeds a dynamically scaled threshold. The rule is:
    **`Actual Count > (Average Count × Area Coefficient)`**

2.  **Tagging Hierarchy**: To avoid redundancy, the following hierarchy will be applied:
    * **`#public_transport_hub`**: Assigned only if a district meets the hub criteria for **both** bus/tram **AND** U-Bahn networks.
    * **`#bus_tram_hub` / `#uban_hub`**: These more specific tags are assigned only if a district qualifies as a hub for one transport type, but not both. A district tagged as `#public_transport_hub` will not receive these secondary tags.
3.  **Current Implementation Status**: The script located at `labels-yelnikova/script_transport.ipynb` currently calculates the district area coefficients and filters the data according to the hub identification rule. However, it does not yet implement the final tagging hierarchy to check for and prevent the assignment of redundant tags.

---
### 3. Accessibility Tagging Logic

All tags discussed in this section (`#daily_convenience`, `#highly_convenient`, `#commercial_hotspot`) are part of the **Amenities** category in the overall tag taxonomy. This logic uses a scoring system to measure the convenience of districts based on key local services.

* **Scoring System**: A district receives **1 point** for each amenity category (banks, post offices, supermarkets) where its density of services is significantly above the city-wide average, using the same scaled threshold logic as the transport hubs. This creates a score from 0 to 3 for each district.

* **Tagging Hierarchy**: Based on the score, districts are assigned one of the following tags:
    * **`#daily_convenience` (Score: 2 point)**: Assigned to districts that are a hub for **two** of the three amenity categories.
    * **`#highly_convenient` (Score: 3 points)**: Assigned to districts that are hubs for **three** of the three amenity categories.
    * **`#commercial_hotspot` (Score: 3 points + Mall)**: This top-tier tag is assigned only to districts that are hubs for **all three** amenity categories **AND** have at least one shopping mall.
      
    *Note: The final check for a shopping mall will be implemented once the `malls` dataset is complete.*

**Current Implementation Status**: The script located at `labels-yelnikova/script_accesebility.ipynb` currently calculates the amenity score for each district based on banks, post offices, and supermarkets. It then assigns the `#daily_convenience` (score of 2) and `#highly_convenient` (score of 3) tags. However, it does not yet include the final check for shopping malls required to assign the `#commercial_hotspot` tag.

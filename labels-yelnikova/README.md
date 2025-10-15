# Berlin District Analysis & Labeling

## Project Overview

This project analyzes various datasets related to Berlin's districts to assign a comprehensive set of descriptive tags. The goal is to create a structured labeling system that describes each district's character.

The detailed methodology for calculating and assigning tags is described below. The complete taxonomy of all available tags and their definitions is documented in the **[common_labels/README.md](common_labels/README.md)** file.

---
### Required Missing Tables

The list below shows the tables that are required to implement the logic for certain labels:

* **`praxises`**: required for the `#healthcare` tag group (presence of medical practices) and `#family_friendly` (presence of pediatricians) labels.
* **`parking`**, **`highway_access`**: required for the `#car_friendly` label.
* **`night_clubs`**: required for the `#active_nightlife` label.
* **`museums`**: required for the `#cultural_hub` label.
  
---
## Methodology

### 1. Area Coefficient Calculation

To account for significant differences in the geographical size of the districts, a normalization coefficient was calculated.

1.  **Area Calculation**: The area of each district was calculated in square kilometers (km²) using its geospatial data.
2.  **Average Area**: The average area of all districts was determined.
3.  **Coefficient Assignment**: Each district was assigned an `area_coefficient` based on the following formula:

    $$
    \text{Coefficient}_{\text{district}} = \frac{\text{Area}_{\text{district}}}{\text{Area}_{\text{average}}}
    $$

This coefficient represents how much larger or smaller a district is compared to the average. It is used to create a scaled, fair threshold for evaluating metrics.

#### Database Implementation
To optimize performance, these calculations are performed directly in the database using PostGIS. The SQL script used to create and populate the table is located at `labels-yelnikova/creating_district_attributes.sql`. The results are stored in a persistent table named **`berlin_source_data.district_attributes`**, which contains the `district_id`, `area_sq_km`, and `area_coefficient`, eliminating the need for repeated calculations.

### 2. Centralized Feature Table

To streamline the labeling process and improve performance, a centralized feature table has been created at **`berlin_labels.district_features`**.

This table contains pre-aggregated data for each district (e.g., the total count of bus stops, banks, etc.), eliminating the need for each script to perform these calculations on the fly. All labeling scripts should now source their data from this single, efficient table.

### How to Contribute

If your tagging logic requires a new, calculated metric (like the count of kindergartens or the total length of bike lanes), you must **add the corresponding column to this central feature table**. Please update the main SQL script responsible for creating this table to include your new feature. This ensures that all calculated data is available in one consistent location for the entire project.

The script for creating and populating this table can be found at: `labels-yelnikova/creating_district_features.sql`

## 3. Final Tag Table

To store the final output of the labeling scripts, a dedicated table has been created at **`berlin_labels.district_labels_new`**.

This table has a standardized structure (`district_id`, `category`, `label`) and is designed to aggregate the results from all individual analysis scripts. A primary key on `(district_id, label)` prevents duplicate entries, and a foreign key links `district_id` to the main `districts` table to ensure data integrity.

The SQL script used to create this table is located at `labels-yelnikova/creating_district_labels_new.sql`. Individual scripts should now be configured to append their results to this central table.

---
## Detailed Tagging Logic
### 1. Transport Hub Tagging Logic

All tags discussed in this section (`#public_transport_hub`, `#bus_tram_hub`, `#uban_hub`) are part of the **Mobility** category in the overall tag taxonomy. A hierarchical logic was established to identify and assign these tags based on the quality of a district's public transport infrastructure.

1.  **Hub Identification Rule**: A district is considered a "hub" for a specific transport type if its total number of stops/stations exceeds a dynamically scaled threshold. The rule is:
    **`Actual Count > (Average Count × Area Coefficient)`**

2.  **Tagging Hierarchy**: To avoid redundancy, the following hierarchy will be applied:
    * **`#public_transport_hub`**: Assigned only if a district meets the hub criteria for **both** bus/tram **AND** U-Bahn networks.
    * **`#bus_tram_hub` / `#uban_hub`**: These more specific tags are assigned only if a district qualifies as a hub for one transport type, but not both. A district tagged as `#public_transport_hub` will not receive these secondary tags.
3.  **Current Implementation Status**: The script located at `labels-yelnikova/script_transport.ipynb` currently calculates the district area coefficients and filters the data according to the hub identification rule. However, it does not yet implement the final tagging hierarchy to check for and prevent the assignment of redundant tags.

### 2. Accessibility Tagging Logic

All tags discussed in this section (`#daily_convenience`, `#highly_convenient`, `#commercial_hotspot`) are part of the **Amenities** category in the overall tag taxonomy. This logic uses a scoring system to measure the convenience of districts based on key local services.

* **Scoring System**: A district receives **1 point** for each amenity category (banks, post offices, supermarkets) where its density of services is significantly above the city-wide average, using the same scaled threshold logic as the transport hubs. This creates a score from 0 to 3 for each district.

* **Tagging Hierarchy**: Based on the score, districts are assigned one of the following tags:
    * **`#daily_convenience` (Score: 2 point)**: Assigned to districts that are a hub for **two** of the three amenity categories.
    * **`#highly_convenient` (Score: 3 points)**: Assigned to districts that are hubs for **three** of the three amenity categories.
    * **`#commercial_hotspot` (Score: 3 points + Mall)**: This top-tier tag is assigned only to districts that are hubs for **all three** amenity categories **AND** have at least one shopping mall.
      
    *Note: The final check for a shopping mall will be implemented once the `malls` dataset is complete.*

**Current Implementation Status**: The script located at `labels-yelnikova/script_accesebility.ipynb` currently calculates the amenity score for each district based on banks, post offices, and supermarkets. It then assigns the `#daily_convenience` (score of 2) and `#highly_convenient` (score of 3) tags. However, it does not yet include the final check for shopping malls required to assign the `#commercial_hotspot` tag.

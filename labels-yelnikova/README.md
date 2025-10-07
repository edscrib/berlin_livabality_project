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
#public_transport_hub, #walkable, #commuter_zone, #bike_friendly, #car_friendly

### #amenities:
#healthcare, #shopping, #sports_facilities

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

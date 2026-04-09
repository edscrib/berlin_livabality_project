WITH num_hospitals AS (
    SELECT SUM(hospital_count) AS total_hospitals
    FROM berlin_labels.district_features
),
num_pharmacies AS (
    SELECT SUM(pharmacy_count) AS total_pharmacies
    FROM berlin_labels.district_features
),
num_bike_lanes AS (
    SELECT SUM(bike_lane_count) AS total_bike_lanes
    FROM berlin_labels.district_features
),
num_bus_stops AS (
    SELECT SUM(bus_tram_stop_count) AS total_bus_tram_stops 
    FROM berlin_labels.district_features
),
num_sbahn AS (
    SELECT SUM(sbahn_station_count) AS total_sbahn_station
    FROM berlin_labels.district_features
),
crime_latest_year AS (
    SELECT SUM(total_crime_cases_latest_year) AS total_crime_latest_year
    FROM berlin_labels.district_features
),
num_culture_places AS (
    SELECT SUM(num_culture_places) AS total_culture_places
    FROM berlin_labels.district_features
),
num_art_places AS (   -- ✅ NEW
    SELECT SUM(num_art_places) AS total_art_places
    FROM berlin_labels.district_features
)

SELECT 
    f.district_id,
    d.district,
    f.hospital_count,
    f.pharmacy_count,
    f.bike_lane_count,
    f.bus_tram_stop_count,
    f.sbahn_station_count,
    f.num_culture_places,
    f.num_art_places,                 
    f.total_crime_cases_latest_year,
    num_hospitals.total_hospitals,
    num_pharmacies.total_pharmacies,
    num_bike_lanes.total_bike_lanes,
    num_bus_stops.total_bus_tram_stops,
    num_sbahn.total_sbahn_station,
    num_culture_places.total_culture_places,
    num_art_places.total_art_places,  
    crime_latest_year.total_crime_latest_year
FROM berlin_labels.district_features f
LEFT JOIN berlin_source_data.districts d
    ON f.district_id = d.district_id
CROSS JOIN num_hospitals
CROSS JOIN num_pharmacies
CROSS JOIN num_bike_lanes
CROSS JOIN num_bus_stops
CROSS JOIN num_sbahn
CROSS JOIN num_culture_places
CROSS JOIN num_art_places     
CROSS JOIN crime_latest_year;


--------------------------------------------

  WITH long_term_listings AS (
  SELECT district_id,
         COUNT(DISTINCT id) AS num_of_listings,
         AVG(price_euro) AS avg_price
  FROM long_term_listings
  GROUP BY district_id
),

food_markets AS (
  SELECT district_id,
         COUNT(DISTINCT id) AS num_of_food_markets
  FROM food_markets
  GROUP BY district_id
),

job_centers AS (
  SELECT district_id,
         COUNT(DISTINCT id) AS num_of_centers
  FROM job_centers
  GROUP BY district_id
),

government_offices AS (
  SELECT district_id,
         COUNT(DISTINCT id) AS num_of_offices
  FROM government_offices
  GROUP BY district_id
),

kindergartens AS (
  SELECT district_id,
         COUNT(DISTINCT id) AS num_of_kindergartens
  FROM kindergartens
  GROUP BY district_id
)

SELECT 
  d.*,
  l.num_of_listings,
  l.avg_price,
  fm.num_of_food_markets,
  jc.num_of_centers,
  go.num_of_offices,
  kg.num_of_kindergartens

FROM berlin_source_data.districts d
LEFT JOIN long_term_listings l ON d.district_id = l.district_id
LEFT JOIN food_markets fm ON d.district_id = fm.district_id
LEFT JOIN job_centers jc ON d.district_id = jc.district_id
LEFT JOIN government_offices go ON d.district_id = go.district_id
LEFT JOIN kindergartens kg ON d.district_id = kg.district_id;

----------------------------------------------------

SELECT 
  district_id,
  name AS listing_name,
  latitude,
  longitude
  
FROM long_term_listings

UNION ALL

SELECT 
  district_id,
  name AS market_name,
  latitude,
  longitude
 FROM food_markets

UNION ALL

SELECT 
  district_id,
  center_name AS center_name,
  latitude,
  longitude
FROM job_centers

UNION ALL

SELECT 
  district_id,
  name AS office_name,
  latitude,
  longitude
FROM government_offices

UNION ALL

SELECT 
  district_id,
  name AS kindergartens_name,
  latitude,
  longitude
FROM kindergartens;


SELECT 
  district_id,
  name AS place_name,
  latitude,
  longitude,
  'listing' AS category
FROM long_term_listings

UNION ALL

SELECT 
  district_id,
  name AS place_name,
  latitude,
  longitude,
  'food_market' AS category
FROM food_markets

UNION ALL

SELECT 
  district_id,
  center_name AS place_name,
  latitude,
  longitude,
  'job_center' AS category
FROM job_centers

UNION ALL

SELECT 
  district_id,
  name AS place_name,
  latitude,
  longitude,
  'government_office' AS category
FROM government_offices

UNION ALL

SELECT 
  district_id,
  name AS place_name,
  latitude,
  longitude,
  'kindergarten' AS category
FROM kindergartens;

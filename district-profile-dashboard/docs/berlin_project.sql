select df.*, 
  dsd.district AS district_name,
  dln.category AS features_group, 
  dln.label AS area_features, 
  dsd.geometry AS geometry
from berlin_labels.district_features df
left join berlin_labels.district_labels_new dln 
on df.district_id = dln.district_id
left join berlin_source_data.districts dsd
on df.district_id = dsd.district_id;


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
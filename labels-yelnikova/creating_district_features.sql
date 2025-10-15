-- Drop the table if it already exists to start fresh
DROP TABLE IF EXISTS berlin_labels.district_features;

-- Create the new feature table
CREATE TABLE berlin_labels.district_features AS (
    SELECT
        d.district_id,
        -- Transport columns
        COALESCE(b.bus_tram_stop_count, 0) AS bus_tram_stop_count,
        COALESCE(u.uban_station_count, 0) AS uban_station_count,
        -- Accessibility columns (NEW)
        COALESCE(ba.bank_count, 0) AS bank_count,
        COALESCE(po.post_office_count, 0) AS post_office_count,
        COALESCE(su.supermarket_count, 0) AS supermarket_count
--        COALESCE(ma.mall_count, 0) AS mall_count
    FROM
        berlin_source_data.districts d
    -- Subquery for bus/tram stops
    LEFT JOIN (
        SELECT district_id, COUNT(DISTINCT stop_id) AS bus_tram_stop_count
        FROM berlin_source_data.bus_tram_stops
        GROUP BY district_id
    ) b ON d.district_id = b.district_id
    -- Subquery for U-Bahn stations
    LEFT JOIN (
        SELECT district_id, COUNT(DISTINCT station) AS uban_station_count
        FROM berlin_source_data.ubahn
        GROUP BY district_id
    ) u ON d.district_id = u.district_id
    -- Subquery for banks
    LEFT JOIN (
        SELECT district_id, COUNT(DISTINCT bank_id) AS bank_count
        FROM berlin_source_data.banks
        GROUP BY district_id
    ) ba ON d.district_id = ba.district_id
    -- Subquery for post offices
    LEFT JOIN (
        SELECT district_id, COUNT(DISTINCT id) AS post_office_count
        FROM berlin_source_data.post_offices
        GROUP BY district_id
    ) po ON d.district_id = po.district_id
    -- Subquery for supermarkets
    LEFT JOIN (
        SELECT district_id, COUNT(DISTINCT store_id) AS supermarket_count
        FROM berlin_source_data.supermarkets
        GROUP BY district_id
    ) su ON d.district_id = su.district_id
    -- Subquery for malls
--    LEFT JOIN (
--        SELECT district_id, COUNT(DISTINCT id) AS mall_count
--        FROM berlin_source_data.malls
--        GROUP BY district_id
--    ) ma ON d.district_id = ma.district_id
);

-- Check the final table
SELECT * FROM berlin_labels.district_features;
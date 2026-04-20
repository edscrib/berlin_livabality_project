WITH base AS (
SELECT
    f.district_id,
    d.district,

    -- Accessibility
    (
        f.bus_tram_stop_count +
        f.uban_station_count +
        f.sbahn_station_count +
        f.bike_lane_count +
        f.total_bike_lane_km
    )::numeric AS accessibility_score,

    -- Convenience
    (
        f.supermarket_count +
        f.mall_count +
        f.bank_count +
        f.post_office_count +
        f.restaurant_count +
        f.cafe_count +
        COALESCE(b.bakery_count, 0)
    )::numeric AS convenience_score,

    --  Healthcare
    (
        f.hospital_count +
        f.pharmacy_count +
        f.dental_office_count +
        COALESCE(k.kindergartens_count, 0) +
        f.total_primary_adult_score +
        f.total_pediatric_score +
        f.specialist_score_total
    )::numeric AS healthcare_score,

    -- Leisure
    (
        f.num_sport_clubs +
        f.num_gyms +
        f.num_pools +
        f.num_culture_places +
        f.num_art_places +
        f.num_music_places +
        f.evening_venue_count_9pm_11pm +
        f.late_venue_count_after_11pm +
        f.night_club_count +
        f.bar_count
    )::numeric AS leisure_score,

    --  Safety
    (
        1.0 / (COALESCE(f.total_crime_cases_latest_year, 1) + 1)
    )::numeric AS safety_score,

    --  Housing
    (
        COALESCE(l.long_term_listing_count, 0) +
        COALESCE(l.avg_rooms, 0) +
        (1.0 / (COALESCE(l.avg_price_euro, 1) + 1))
    )::numeric AS housing_score

FROM berlin_labels.district_features f

LEFT JOIN berlin_source_data.districts d
    ON f.district_id = d.district_id

LEFT JOIN (
    SELECT district_id, COUNT(DISTINCT id) AS kindergartens_count
    FROM berlin_source_data.kindergartens
    GROUP BY district_id
) k ON f.district_id = k.district_id

LEFT JOIN (
    SELECT district_id, COUNT(DISTINCT id) AS bakery_count
    FROM berlin_source_data.bakeries
    GROUP BY district_id
) b ON f.district_id = b.district_id

LEFT JOIN (
    SELECT
        district_id,
        COUNT(DISTINCT id) AS long_term_listing_count,
        AVG(price_euro) AS avg_price_euro,
        AVG(number_of_rooms) AS avg_rooms
    FROM berlin_source_data.long_term_listings
    GROUP BY district_id
) l ON f.district_id = l.district_id
),

normalized AS (
SELECT
    district_id,
    district,

    -- Normalize (force numeric)
    (
        100 * (accessibility_score - MIN(accessibility_score) OVER()) /
        NULLIF(MAX(accessibility_score) OVER() - MIN(accessibility_score) OVER(), 0)
    )::numeric AS accessibility_score,

    (
        100 * (convenience_score - MIN(convenience_score) OVER()) /
        NULLIF(MAX(convenience_score) OVER() - MIN(convenience_score) OVER(), 0)
    )::numeric AS convenience_score,

    (
        100 * (healthcare_score - MIN(healthcare_score) OVER()) /
        NULLIF(MAX(healthcare_score) OVER() - MIN(healthcare_score) OVER(), 0)
    )::numeric AS healthcare_score,

    (
        100 * (leisure_score - MIN(leisure_score) OVER()) /
        NULLIF(MAX(leisure_score) OVER() - MIN(leisure_score) OVER(), 0)
    )::numeric AS leisure_score,

    (
        100 * (safety_score - MIN(safety_score) OVER()) /
        NULLIF(MAX(safety_score) OVER() - MIN(safety_score) OVER(), 0)
    )::numeric AS safety_score,

    (
        100 * (housing_score - MIN(housing_score) OVER()) /
        NULLIF(MAX(housing_score) OVER() - MIN(housing_score) OVER(), 0)
    )::numeric AS housing_score

FROM base
)

SELECT
    district_id,
    district,

    -- 
    ROUND(accessibility_score, 1) AS accessibility_score,
    ROUND(convenience_score, 1) AS convenience_score,
    ROUND(healthcare_score, 1) AS healthcare_score,
    ROUND(leisure_score, 1) AS leisure_score,
    ROUND(safety_score, 1) AS safety_score,
    ROUND(housing_score, 1) AS housing_score,

    ROUND(
        (
            COALESCE(accessibility_score, 0) +
            COALESCE(convenience_score, 0) +
            COALESCE(healthcare_score, 0) +
            COALESCE(leisure_score, 0) +
            COALESCE(safety_score, 0) +
            COALESCE(housing_score, 0)
        ) / 6
    , 1) AS overall_livability_score

FROM normalized
ORDER BY overall_livability_score DESC;

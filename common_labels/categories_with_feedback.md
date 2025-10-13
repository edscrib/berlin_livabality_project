In general, great work! I just want to remind you that any hashtag we create should be **very specific**. You should be able to understand what it means just by looking at it. We try to avoid overly general hashtags like #healthy or #sporty because they aren’t fully transparent. Ideally, when you look at a hashtag, you should understand almost immediately what it means and, if possible, what kind of calculation or metric was used to assign it.  



| **Category** | **Label** | **Description** | **Main Tables / Notes** | **Preliminary Logic** | **Team Lead Feedback** |
|--------------|-----------|----------------|------------------------|----------------------|----------------------|
| **Economy & Real Estate** | #affordable | Districts with below-average rent and land prices | rent_stats_per_neighborhood, long_term_listings | — | Focus on **rent** as the main factor. Below-average rent is sufficient; land prices can be de-emphasized. |
| | #middleclass | Balanced rent prices and moderate land costs | rent_stats_per_neighborhood, land_prices | — | Focus on **balanced/moderate rent**. Keep tables: `rent_stats_per_neighborhood`, `long_term_listings`. |
| | #upscale | High-income or luxury real estate zones | land_prices, rent_stats_per_neighborhood | — | Focus on **higher-end rent** rather than land prices. |
| **Community & Lifestyle** | #nightlife | Lively area with many bars, clubs, and restaurants | venues, social_clubs_activities | — | Looks good. Could be “lively nightlife” or “active nightlife.” |
| | #student_hub | Concentration of students and universities | universities, rent_stats_per_neighborhood | — | Looks good. |
| | #foodie | High concentration of restaurants, cafes, and markets | venues | — | Could be clearer: “high concentration of restaurants/cafes” or “grateful foodies.” |
| | #cultural_hub | Cultural density: museums, galleries, art spaces | venues, social_clubs_activities | — | Fine as is. |
| | #historic | Districts with heritage sites or protected buildings | venues, milieuschutz_protection_zones | — | Fine as is. |
| | #touristic | High density of short-term rentals | short_term_listings, venues | — | Currently confusing. Consider “touristic-friendly rent” or “short-term listings” to clarify. |
| | #creative_scene | Coworking and artistic community areas | venues, social_clubs_activities | — | Could be “art block,” “art neighborhood,” or “art district.” |
| | #family_friendly | Safe and calm areas with parks, schools, playgrounds | schools, parks, playgrounds, venues | — | Fine, but note it’s derived from other labels (#safe, calm, etc.). |
| | #pet_friendly | Pet services and open spaces | vet_clinics, parks, social_clubs_activities | — | Fine. |
| | #safe | Low crime rate districts | crime_statistics | — | Rename to “low crime” or “low crime rate” for clarity. |
| **Green & Environment** | #green | High park and playground density | parks, playgrounds, districts | — | Make it more specific: e.g., “lots of parks” or “high concentration of playgrounds.” Keep “green” as overarching category. |
| | #quiet | Low density of venues and transport (calm area) | bus_tram_stops, venues | — | Could be misleading. Low density of venues/transport might indicate disconnected or industrial areas. Consider redefining. |
| | #spacious | Large open spaces and low population density | districts_pop_stat, parks | — | Consider renaming to “low population density” for clarity. |
| | #waterside | Near lakes, rivers, or canals | — | — | Seems okay, but might be confused with health-related metrics. Consider clarifying. |
| | #healthy | Assigned to districts meeting multiple criteria (#green, #quiet) | — | Currently ambiguous. Should reflect truly healthy environment: parks, calm, safe. Avoid overly generic. |
| **Mobility & Accessibility** | #bike_friendly | High number of bike paths and bike stations | venues | — | Looks good. |
| | #car_friendly | Infrastructure supports private vehicle use; parking and highway access | parking (not yet in DB) | — | Conceptually fine, but implementation might not be ready yet. |
| | #public_transport_hub | Top-tier connection point with multiple modes intersecting | ubahn, bus_tram_stops | Actual Count > (Average × Area Coefficient) | Good. Clear definition. |
| | #uban_hub | High density of U-Bahn stations | ubahn | uban_station_count > (average × area coefficient), not #bus_tram_hub | Good distinction. |
| | #bus_tram_hub | High density of bus/tram stops | bus_tram_stops | bus_tram_stop_count > (average × area coefficient), not #uban_hub | Good distinction. |
| | #commuter_zone | Residential district with fast transport to city center | — | — | Good split from #remote. Clear distinction. |
| | #remote | Geographically distant, poorly connected district | — | — | Good split from #commuter_zone. |
| **Amenities & Services** | #sporty | Many gyms, pools, and sports facilities | pools, social_clubs_activities, gyms | num_sport_facilities / km² > avg_city, num_sport_facilities / population > avg_city | Consider renaming: “lots of gyms,” “diverse sports facilities,” or “sport-dedicated area.” Avoid generic “sporty.” |
| | #healthcare | Quality and availability of medical infrastructure | hospitals, pharmacies, dental_clinics, praxises (not in DB) | — | Too generic. Could be “high concentration of hospitals,” “hospitals nearby,” “lots of dental clinics,” or “walkable healthcare access.” |
| | #daily_convenience | Well-serviced in at least two key amenity categories | banks, post_offices, supermarkts | Amenity score = 2 | Good. Could include additional layers in future. |
| | #highly_convenient | Exceptionally well-serviced across all essential categories | banks, post_offices, supermarkts | Amenity score = 3; not assigned if also #commercial_hotspot | Fine. |
| | #commercial_hotspot | Major commercial & retail center | malls, banks, post_offices, supermarkts | Amenity score = 3 AND at least one shopping mall | Good. Clear definition. |

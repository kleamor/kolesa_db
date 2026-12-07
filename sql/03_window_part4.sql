SET search_path TO kolesa, public;

-- P4 Q1. Explicit ROWS frame: running count of listings by city.
SELECT l.listing_id, c.city_name, l.posted_at,
       COUNT(*) OVER (PARTITION BY l.city_id ORDER BY l.posted_at, l.listing_id
                      ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_count
FROM listings AS l JOIN cities AS c ON c.city_id = l.city_id
ORDER BY c.city_name, l.posted_at, l.listing_id;

-- P4 Q2. Physical three-row moving price average for each brand.
SELECT l.listing_id, b.brand_name, l.posted_at, l.asking_price_kzt,
       ROUND(AVG(l.asking_price_kzt) OVER (
           PARTITION BY b.brand_id ORDER BY l.posted_at, l.listing_id
           ROWS BETWEEN 2 PRECEDING AND CURRENT ROW),0) AS moving_avg_3_kzt
FROM listings AS l JOIN vehicles AS v ON v.vehicle_id = l.vehicle_id
JOIN models AS m ON m.model_id = v.model_id
JOIN brands AS b ON b.brand_id = m.brand_id
ORDER BY b.brand_name, l.posted_at, l.listing_id;

-- P4 Q3. Value-based RANGE: count listings within 1m KZT below current price.
SELECT listing_id, asking_price_kzt,
       COUNT(*) OVER (ORDER BY asking_price_kzt
                      RANGE BETWEEN 1000000 PRECEDING AND CURRENT ROW) AS nearby_price_count
FROM listings ORDER BY asking_price_kzt, listing_id;

-- P4 Q4. Previous asking price in the same brand.
SELECT l.listing_id, b.brand_name, l.posted_at, l.asking_price_kzt,
       LAG(l.asking_price_kzt) OVER (
           PARTITION BY b.brand_id ORDER BY l.posted_at, l.listing_id
       ) AS previous_brand_price_kzt
FROM listings AS l JOIN vehicles AS v ON v.vehicle_id = l.vehicle_id
JOIN models AS m ON m.model_id = v.model_id
JOIN brands AS b ON b.brand_id = m.brand_id
ORDER BY b.brand_name, l.posted_at, l.listing_id;

-- P4 Q5. Next listing price in a city by posting order.
SELECT l.listing_id, c.city_name, l.posted_at, l.asking_price_kzt,
       LEAD(l.asking_price_kzt) OVER (
           PARTITION BY l.city_id ORDER BY l.posted_at, l.listing_id
       ) AS next_city_price_kzt
FROM listings AS l JOIN cities AS c ON c.city_id = l.city_id
ORDER BY c.city_name, l.posted_at, l.listing_id;

-- P4 Q6. Cheapest asking price repeated for every listing of its brand.
SELECT l.listing_id, b.brand_name, l.asking_price_kzt,
       FIRST_VALUE(l.asking_price_kzt) OVER (
           PARTITION BY b.brand_id ORDER BY l.asking_price_kzt, l.listing_id
           ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
       ) AS brand_minimum_kzt
FROM listings AS l JOIN vehicles AS v ON v.vehicle_id = l.vehicle_id
JOIN models AS m ON m.model_id = v.model_id
JOIN brands AS b ON b.brand_id = m.brand_id
ORDER BY b.brand_name, l.asking_price_kzt, l.listing_id;

-- P4 Q7. Full-frame LAST_VALUE is the brand maximum, not the current row.
SELECT l.listing_id, b.brand_name, l.asking_price_kzt,
       LAST_VALUE(l.asking_price_kzt) OVER (
           PARTITION BY b.brand_id ORDER BY l.asking_price_kzt, l.listing_id
           ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
       ) AS brand_maximum_kzt
FROM listings AS l JOIN vehicles AS v ON v.vehicle_id = l.vehicle_id
JOIN models AS m ON m.model_id = v.model_id
JOIN brands AS b ON b.brand_id = m.brand_id
ORDER BY b.brand_name, l.asking_price_kzt, l.listing_id;

-- P4 Q8. Second cheapest listing price in each city; NULL if only one row.
SELECT l.listing_id, c.city_name, l.asking_price_kzt,
       NTH_VALUE(l.asking_price_kzt, 2) OVER (
           PARTITION BY l.city_id ORDER BY l.asking_price_kzt, l.listing_id
           ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
       ) AS city_second_cheapest_kzt
FROM listings AS l JOIN cities AS c ON c.city_id = l.city_id
ORDER BY c.city_name, l.asking_price_kzt, l.listing_id;

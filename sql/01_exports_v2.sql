-- Parts 1 and 2. CSV and JSON query exports for the fresh project database.
SET search_path TO kolesa, public;

-- Part 1, export 1: active Almaty and Astana listings within a price range.
COPY (
    SELECT l.listing_id, b.brand_name, m.model_name, c.city_name,
           v.manufacture_year, l.asking_price_kzt, l.posted_at
    FROM listings AS l
    JOIN vehicles AS v ON v.vehicle_id = l.vehicle_id
    JOIN models AS m ON m.model_id = v.model_id
    JOIN brands AS b ON b.brand_id = m.brand_id
    JOIN cities AS c ON c.city_id = l.city_id
    WHERE l.status = 'active'
      AND c.city_name IN ('Almaty','Astana')
      AND l.asking_price_kzt BETWEEN 6000000 AND 15000000
    ORDER BY l.asking_price_kzt DESC, l.listing_id
) TO 'C:/Users/ching/Documents/ExtendedDateBase/Kolesa_Project/exports/active_city_listings_redo.csv'
WITH (FORMAT CSV, HEADER TRUE, ENCODING 'UTF8');

-- Part 1, export 2: brand summary with count and price statistics.
COPY (
    SELECT b.brand_name, COUNT(*) AS listing_count,
           ROUND(AVG(l.asking_price_kzt),0) AS average_price_kzt,
           MIN(l.asking_price_kzt) AS minimum_price_kzt,
           MAX(l.asking_price_kzt) AS maximum_price_kzt
    FROM listings AS l
    JOIN vehicles AS v ON v.vehicle_id = l.vehicle_id
    JOIN models AS m ON m.model_id = v.model_id
    JOIN brands AS b ON b.brand_id = m.brand_id
    WHERE l.status IN ('active','reserved','sold')
    GROUP BY b.brand_name
    HAVING COUNT(*) >= 2
    ORDER BY listing_count DESC, b.brand_name
) TO 'C:/Users/ching/Documents/ExtendedDateBase/Kolesa_Project/exports/brand_summary_redo.csv'
WITH (FORMAT CSV, HEADER TRUE, ENCODING 'UTF8');

-- Part 2, export 1: public fields from active Toyota and Hyundai listings.
COPY (
    SELECT json_agg(row_to_json(q) ORDER BY q.listing_id)::text
    FROM (
        SELECT l.listing_id, b.brand_name, m.model_name, c.city_name,
               v.manufacture_year, v.mileage_km, l.asking_price_kzt
        FROM listings AS l
        JOIN vehicles AS v ON v.vehicle_id = l.vehicle_id
        JOIN models AS m ON m.model_id = v.model_id
        JOIN brands AS b ON b.brand_id = m.brand_id
        JOIN cities AS c ON c.city_id = l.city_id
        WHERE l.status = 'active' AND b.brand_name IN ('Toyota','Hyundai')
    ) AS q
) TO 'C:/Users/ching/Documents/ExtendedDateBase/Kolesa_Project/exports/active_toyota_hyundai_redo.json';

-- Part 2, export 2: completed sales ordered by the sale date.
COPY (
    SELECT json_agg(row_to_json(q) ORDER BY q.sold_at, q.sale_id)::text
    FROM (
        SELECT s.sale_id, s.sold_at, b.brand_name, m.model_name,
               c.city_name, l.asking_price_kzt, s.sale_price_kzt
        FROM sales AS s
        JOIN listings AS l ON l.listing_id = s.listing_id
        JOIN cities AS c ON c.city_id = l.city_id
        JOIN vehicles AS v ON v.vehicle_id = l.vehicle_id
        JOIN models AS m ON m.model_id = v.model_id
        JOIN brands AS b ON b.brand_id = m.brand_id
    ) AS q
) TO 'C:/Users/ching/Documents/ExtendedDateBase/Kolesa_Project/exports/sold_listings_redo.json';

SET search_path TO kolesa, public;

-- P3 Q1. Overall average listing price stays visible on every row.
SELECT listing_id, asking_price_kzt,
       ROUND(AVG(asking_price_kzt) OVER (),0) AS overall_average_kzt
FROM listings ORDER BY listing_id;

-- P3 Q2. City-specific average without collapsing individual listings.
SELECT l.listing_id, c.city_name, l.asking_price_kzt,
       ROUND(AVG(l.asking_price_kzt) OVER (PARTITION BY l.city_id),0) AS city_average_kzt
FROM listings AS l JOIN cities AS c ON c.city_id = l.city_id
ORDER BY c.city_name, l.listing_id;

-- P3 Q3. Accumulated asking value in each brand by posting order.
SELECT l.listing_id, b.brand_name, l.posted_at, l.asking_price_kzt,
       SUM(l.asking_price_kzt) OVER (
           PARTITION BY b.brand_id ORDER BY l.posted_at, l.listing_id
       ) AS brand_cumulative_kzt
FROM listings AS l JOIN vehicles AS v ON v.vehicle_id = l.vehicle_id
JOIN models AS m ON m.model_id = v.model_id
JOIN brands AS b ON b.brand_id = m.brand_id
ORDER BY b.brand_name, l.posted_at, l.listing_id;

-- P3 Q4. Price RANK inside each brand; gaps follow ties.
SELECT l.listing_id, b.brand_name, l.asking_price_kzt,
       RANK() OVER (PARTITION BY b.brand_id ORDER BY l.asking_price_kzt DESC) AS brand_price_rank
FROM listings AS l JOIN vehicles AS v ON v.vehicle_id = l.vehicle_id
JOIN models AS m ON m.model_id = v.model_id
JOIN brands AS b ON b.brand_id = m.brand_id
ORDER BY b.brand_name, brand_price_rank, l.listing_id;

-- P3 Q5. Dense city price rank; no gaps after tied prices.
SELECT l.listing_id, c.city_name, l.asking_price_kzt,
       DENSE_RANK() OVER (PARTITION BY l.city_id ORDER BY l.asking_price_kzt DESC) AS city_dense_rank
FROM listings AS l JOIN cities AS c ON c.city_id = l.city_id
ORDER BY c.city_name, city_dense_rank, l.listing_id;

-- P3 Q6. A unique chronological row number per city.
SELECT l.listing_id, c.city_name, l.posted_at,
       ROW_NUMBER() OVER (PARTITION BY l.city_id ORDER BY l.posted_at DESC, l.listing_id DESC) AS recency_no
FROM listings AS l JOIN cities AS c ON c.city_id = l.city_id
ORDER BY c.city_name, recency_no;

-- P3 Q7. Assign listings to four near-equal price buckets.
SELECT listing_id, asking_price_kzt,
       NTILE(4) OVER (ORDER BY asking_price_kzt, listing_id) AS price_quartile
FROM listings ORDER BY asking_price_kzt, listing_id;

-- Part 8: five representative project queries for index analysis.
-- The base database is intentionally small (18 listings), so PostgreSQL may correctly prefer Seq Scan.

-- Query 1: Part 1 active listings by city and price.
SELECT listing_id, title, asking_price_kzt
FROM kolesa.listings
WHERE city_id IN (1, 2) AND status = 'active'
  AND asking_price_kzt BETWEEN 6000000 AND 15000000
ORDER BY asking_price_kzt;
EXPLAIN (ANALYZE, BUFFERS) SELECT listing_id, title, asking_price_kzt
FROM kolesa.listings
WHERE city_id IN (1, 2) AND status = 'active'
  AND asking_price_kzt BETWEEN 6000000 AND 15000000
ORDER BY asking_price_kzt;
CREATE INDEX IF NOT EXISTS idx_listings_active_city_price
ON kolesa.listings (city_id, asking_price_kzt) WHERE status = 'active';
ANALYZE kolesa.listings;
EXPLAIN (ANALYZE, BUFFERS) SELECT listing_id, title, asking_price_kzt
FROM kolesa.listings
WHERE city_id IN (1, 2) AND status = 'active'
  AND asking_price_kzt BETWEEN 6000000 AND 15000000
ORDER BY asking_price_kzt;

-- Query 2: inquiries by buyer and status, ordered by date.
SELECT inquiry_id, listing_id, inquiry_date, status
FROM kolesa.inquiries
WHERE buyer_id = 1 AND status = 'new'
ORDER BY inquiry_date DESC;
EXPLAIN (ANALYZE, BUFFERS) SELECT inquiry_id, listing_id, inquiry_date, status
FROM kolesa.inquiries
WHERE buyer_id = 1 AND status = 'new'
ORDER BY inquiry_date DESC;
CREATE INDEX IF NOT EXISTS idx_inquiries_new_buyer_date
ON kolesa.inquiries (buyer_id, inquiry_date DESC) WHERE status = 'new';
ANALYZE kolesa.inquiries;
EXPLAIN (ANALYZE, BUFFERS) SELECT inquiry_id, listing_id, inquiry_date, status
FROM kolesa.inquiries
WHERE buyer_id = 1 AND status = 'new'
ORDER BY inquiry_date DESC;

-- Query 3: completed sales since October 2026.
SELECT sale_id, listing_id, sold_at, sale_price_kzt
FROM kolesa.sales
WHERE sold_at >= DATE '2026-10-01'
ORDER BY sold_at;
EXPLAIN (ANALYZE, BUFFERS) SELECT sale_id, listing_id, sold_at, sale_price_kzt
FROM kolesa.sales
WHERE sold_at >= DATE '2026-10-01'
ORDER BY sold_at;
CREATE INDEX IF NOT EXISTS idx_sales_sold_at
ON kolesa.sales (sold_at);
ANALYZE kolesa.sales;
EXPLAIN (ANALYZE, BUFFERS) SELECT sale_id, listing_id, sold_at, sale_price_kzt
FROM kolesa.sales
WHERE sold_at >= DATE '2026-10-01'
ORDER BY sold_at;

-- Query 4: newer, low-mileage vehicles.
SELECT vehicle_id, manufacture_year, mileage_km
FROM kolesa.vehicles
WHERE manufacture_year >= 2020 AND mileage_km < 70000
ORDER BY manufacture_year DESC, mileage_km;
EXPLAIN (ANALYZE, BUFFERS) SELECT vehicle_id, manufacture_year, mileage_km
FROM kolesa.vehicles
WHERE manufacture_year >= 2020 AND mileage_km < 70000
ORDER BY manufacture_year DESC, mileage_km;
CREATE INDEX IF NOT EXISTS idx_vehicles_year_mileage
ON kolesa.vehicles (manufacture_year DESC, mileage_km);
ANALYZE kolesa.vehicles;
EXPLAIN (ANALYZE, BUFFERS) SELECT vehicle_id, manufacture_year, mileage_km
FROM kolesa.vehicles
WHERE manufacture_year >= 2020 AND mileage_km < 70000
ORDER BY manufacture_year DESC, mileage_km;

-- Query 5: recent active listings.
SELECT listing_id, title, asking_price_kzt, posted_at
FROM kolesa.listings
WHERE status = 'active' AND posted_at >= DATE '2026-10-01'
ORDER BY posted_at DESC;
EXPLAIN (ANALYZE, BUFFERS) SELECT listing_id, title, asking_price_kzt, posted_at
FROM kolesa.listings
WHERE status = 'active' AND posted_at >= DATE '2026-10-01'
ORDER BY posted_at DESC;
CREATE INDEX IF NOT EXISTS idx_listings_active_posted_at
ON kolesa.listings (posted_at DESC) WHERE status = 'active';
ANALYZE kolesa.listings;
EXPLAIN (ANALYZE, BUFFERS) SELECT listing_id, title, asking_price_kzt, posted_at
FROM kolesa.listings
WHERE status = 'active' AND posted_at >= DATE '2026-10-01'
ORDER BY posted_at DESC;

-- Part 11: run in both kolesa_project_v2 and kolesa_project_v2_restore_check.
SELECT current_database() AS database_name;
SELECT 'app_users' AS table_name, count(*) AS row_count FROM kolesa.app_users
UNION ALL SELECT 'body_types', count(*) FROM kolesa.body_types
UNION ALL SELECT 'brands', count(*) FROM kolesa.brands
UNION ALL SELECT 'cities', count(*) FROM kolesa.cities
UNION ALL SELECT 'favorites', count(*) FROM kolesa.favorites
UNION ALL SELECT 'fuel_types', count(*) FROM kolesa.fuel_types
UNION ALL SELECT 'inquiries', count(*) FROM kolesa.inquiries
UNION ALL SELECT 'listing_photos', count(*) FROM kolesa.listing_photos
UNION ALL SELECT 'listings', count(*) FROM kolesa.listings
UNION ALL SELECT 'models', count(*) FROM kolesa.models
UNION ALL SELECT 'sales', count(*) FROM kolesa.sales
UNION ALL SELECT 'transmissions', count(*) FROM kolesa.transmissions
UNION ALL SELECT 'vehicles', count(*) FROM kolesa.vehicles
ORDER BY table_name;
SELECT l.listing_id, l.status, s.sale_id, s.buyer_id, s.sold_at, s.sale_price_kzt
FROM kolesa.listings AS l JOIN kolesa.sales AS s USING (listing_id)
WHERE s.sale_id=7 AND l.listing_id=1;

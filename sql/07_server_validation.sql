-- Run against the installed PostgreSQL service after migration.
-- Read-only checks; no project data is modified.
SELECT current_database() AS database_name,
       inet_server_port() AS server_port,
       current_user AS connected_as;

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

SELECT rolname,
       rolcanlogin,
       has_table_privilege(rolname, 'kolesa.listings', 'SELECT') AS listings_select,
       has_table_privilege(rolname, 'kolesa.listings', 'UPDATE') AS listings_update,
       has_table_privilege(rolname, 'kolesa.inquiries', 'UPDATE') AS inquiries_update,
       has_table_privilege(rolname, 'kolesa.sales', 'UPDATE') AS sales_update
FROM pg_roles
WHERE rolname LIKE 'kolesa_%'
ORDER BY rolname;

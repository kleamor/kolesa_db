-- Part 6. Table-level rights match the Part 0 access matrix.
REVOKE ALL ON SCHEMA kolesa FROM PUBLIC;
GRANT USAGE ON SCHEMA kolesa TO kolesa_catalog_editor, kolesa_support_operator;

-- Both internal teams may read every demonstration table.
GRANT SELECT ON ALL TABLES IN SCHEMA kolesa
TO kolesa_catalog_editor, kolesa_support_operator;

-- Catalog editors maintain the vehicle and advert content.
GRANT INSERT, UPDATE, DELETE ON kolesa.vehicles, kolesa.listings,
    kolesa.listing_photos TO kolesa_catalog_editor;

-- Support operators manage user messages and completed-sale records.
GRANT INSERT, UPDATE, DELETE ON kolesa.inquiries, kolesa.sales
TO kolesa_support_operator;

SELECT grantee, table_name, privilege_type
FROM information_schema.role_table_grants
WHERE table_schema = 'kolesa'
  AND grantee IN ('kolesa_catalog_editor','kolesa_support_operator')
ORDER BY grantee, table_name, privilege_type;

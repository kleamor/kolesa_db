-- Part 6. SET ROLE makes the privilege checks execute as each group.
SET ROLE kolesa_catalog_editor;
SELECT current_user AS acting_role,
       has_table_privilege(current_user,'kolesa.listings','SELECT') AS can_read_listings,
       has_table_privilege(current_user,'kolesa.listings','UPDATE') AS can_edit_listings,
       has_table_privilege(current_user,'kolesa.inquiries','UPDATE') AS can_edit_inquiries;
SELECT listing_id, title FROM kolesa.listings ORDER BY listing_id LIMIT 3;
BEGIN;
UPDATE kolesa.listings SET title = title WHERE listing_id = 1;
ROLLBACK;
-- pgAdmin may send the whole script as one batch: ROLLBACK can undo SET ROLE.
SET ROLE kolesa_catalog_editor;
DO $$
BEGIN
    UPDATE kolesa.inquiries SET status = 'closed' WHERE inquiry_id = 1;
    RAISE EXCEPTION 'Unexpected privilege: catalog editor edited inquiries';
EXCEPTION WHEN insufficient_privilege THEN
    RAISE NOTICE 'EXPECTED DENIAL: catalog editor cannot update inquiries';
END $$;
RESET ROLE;

SET ROLE kolesa_support_operator;
SELECT current_user AS acting_role,
       has_table_privilege(current_user,'kolesa.inquiries','SELECT') AS can_read_inquiries,
       has_table_privilege(current_user,'kolesa.inquiries','UPDATE') AS can_edit_inquiries,
       has_table_privilege(current_user,'kolesa.vehicles','UPDATE') AS can_edit_vehicles;
SELECT inquiry_id, status FROM kolesa.inquiries ORDER BY inquiry_id LIMIT 3;
BEGIN;
UPDATE kolesa.inquiries SET status = status WHERE inquiry_id = 1;
ROLLBACK;
SET ROLE kolesa_support_operator;
DO $$
BEGIN
    UPDATE kolesa.vehicles SET color = color WHERE vehicle_id = 1;
    RAISE EXCEPTION 'Unexpected privilege: support operator edited vehicles';
EXCEPTION WHEN insufficient_privilege THEN
    RAISE NOTICE 'EXPECTED DENIAL: support operator cannot update vehicles';
END $$;
RESET ROLE;

-- Check two member roles, not only their parent group roles.
SET ROLE kolesa_editor_1;
SELECT current_user AS acting_role,
       has_table_privilege(current_user,'kolesa.listings','UPDATE') AS inherited_catalog_update,
       has_table_privilege(current_user,'kolesa.sales','UPDATE') AS denied_sales_update;
RESET ROLE;
SET ROLE kolesa_support_1;
SELECT current_user AS acting_role,
       has_table_privilege(current_user,'kolesa.sales','UPDATE') AS inherited_sales_update,
       has_table_privilege(current_user,'kolesa.listings','UPDATE') AS denied_listing_update;
RESET ROLE;

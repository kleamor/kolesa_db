SELECT role_name,
       has_table_privilege(role_name, 'kolesa.listings', 'SELECT') AS can_read_listings,
       has_table_privilege(role_name, 'kolesa.listings', 'UPDATE') AS can_edit_listings,
       has_table_privilege(role_name, 'kolesa.inquiries', 'UPDATE') AS can_edit_inquiries,
       has_table_privilege(role_name, 'kolesa.vehicles', 'UPDATE') AS can_edit_vehicles
FROM (VALUES
    ('kolesa_catalog_editor'),
    ('kolesa_support_operator'),
    ('kolesa_editor_1'),
    ('kolesa_support_1')
) AS roles(role_name)
ORDER BY role_name;

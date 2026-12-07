-- Part 9: PostgreSQL system catalogs and information functions.
-- 1. Server version
SELECT current_setting('server_version') AS postgresql_version;
-- 2. Current user
SELECT current_user AS current_user, session_user AS session_user, current_role AS current_role;
-- 3. Current database
SELECT current_database() AS current_database, current_catalog AS current_catalog;
-- 4. Project roles and properties
SELECT rolname, rolcanlogin, rolsuper, rolinherit, rolcreatedb, rolcreaterole,
       rolreplication, rolbypassrls, rolconnlimit
FROM pg_roles WHERE rolname LIKE 'kolesa_%' ORDER BY rolname;
-- 5a. Role memberships
SELECT parent.rolname AS granted_role, member.rolname AS member_role,
       m.inherit_option, m.set_option
FROM pg_auth_members AS m
JOIN pg_roles AS parent ON parent.oid = m.roleid
JOIN pg_roles AS member ON member.oid = m.member
WHERE parent.rolname LIKE 'kolesa_%' OR member.rolname LIKE 'kolesa_%'
ORDER BY parent.rolname, member.rolname;
-- 5b. Effective table privileges
SELECT r.rolname,
       has_table_privilege(r.rolname,'kolesa.listings','SELECT') AS listings_select,
       has_table_privilege(r.rolname,'kolesa.listings','UPDATE') AS listings_update,
       has_table_privilege(r.rolname,'kolesa.vehicles','UPDATE') AS vehicles_update,
       has_table_privilege(r.rolname,'kolesa.inquiries','UPDATE') AS inquiries_update,
       has_table_privilege(r.rolname,'kolesa.sales','UPDATE') AS sales_update
FROM pg_roles AS r WHERE r.rolname LIKE 'kolesa_%' ORDER BY r.rolname;
-- 6. Tables in the project schema
SELECT table_schema, table_name, table_type
FROM information_schema.tables
WHERE table_schema='kolesa' AND table_type='BASE TABLE'
ORDER BY table_name;
-- 7. NOT NULL attributes grouped by table
SELECT table_name, string_agg(column_name, ', ' ORDER BY ordinal_position) AS not_null_columns
FROM information_schema.columns
WHERE table_schema='kolesa' AND is_nullable='NO'
GROUP BY table_name ORDER BY table_name;
-- 8. Table constraints and their definitions
SELECT n.nspname AS schema_name, c.relname AS table_name,
       con.conname AS constraint_name,
       CASE con.contype WHEN 'p' THEN 'PRIMARY KEY' WHEN 'f' THEN 'FOREIGN KEY'
         WHEN 'u' THEN 'UNIQUE' WHEN 'c' THEN 'CHECK' WHEN 'x' THEN 'EXCLUSION'
         ELSE con.contype::text END AS constraint_type,
       pg_get_constraintdef(con.oid, true) AS definition
FROM pg_constraint AS con
JOIN pg_class AS c ON c.oid=con.conrelid
JOIN pg_namespace AS n ON n.oid=c.relnamespace
WHERE n.nspname='kolesa'
ORDER BY c.relname, con.contype, con.conname;


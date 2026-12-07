-- Part 5. Create the two role groups and four member roles if absent.
-- PostgreSQL roles are cluster-wide; this makes the project script rerunnable.
DO $role$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'kolesa_catalog_editor') THEN
        EXECUTE 'CREATE ROLE kolesa_catalog_editor NOLOGIN INHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE';
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'kolesa_support_operator') THEN
        EXECUTE 'CREATE ROLE kolesa_support_operator NOLOGIN NOINHERIT NOSUPERUSER NOCREATEDB NOCREATEROLE';
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'kolesa_editor_1') THEN
        EXECUTE 'CREATE ROLE kolesa_editor_1 LOGIN INHERIT PASSWORD NULL';
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'kolesa_editor_2') THEN
        EXECUTE 'CREATE ROLE kolesa_editor_2 LOGIN INHERIT PASSWORD NULL';
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'kolesa_support_1') THEN
        EXECUTE 'CREATE ROLE kolesa_support_1 LOGIN INHERIT PASSWORD NULL';
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'kolesa_support_2') THEN
        EXECUTE 'CREATE ROLE kolesa_support_2 LOGIN INHERIT PASSWORD NULL';
    END IF;
END
$role$;

GRANT kolesa_catalog_editor TO kolesa_editor_1, kolesa_editor_2
WITH INHERIT TRUE, SET TRUE;
GRANT kolesa_support_operator TO kolesa_support_1, kolesa_support_2
WITH INHERIT TRUE, SET TRUE;

SELECT rolname, rolcanlogin, rolinherit, rolcreatedb, rolcreaterole, rolsuper
FROM pg_roles WHERE rolname LIKE 'kolesa_%' ORDER BY rolname;

SELECT g.rolname AS group_role, u.rolname AS member_role,
       am.inherit_option, am.set_option
FROM pg_auth_members AS am
JOIN pg_roles AS g ON g.oid = am.roleid
JOIN pg_roles AS u ON u.oid = am.member
WHERE g.rolname IN ('kolesa_catalog_editor','kolesa_support_operator')
ORDER BY g.rolname, u.rolname;

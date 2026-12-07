SELECT rolname, rolcanlogin, rolinherit, rolcreatedb, rolcreaterole, rolsuper
FROM pg_roles
WHERE rolname IN (
  'kolesa_catalog_editor','kolesa_support_operator',
  'kolesa_editor_1','kolesa_editor_2','kolesa_support_1','kolesa_support_2'
)
ORDER BY rolname;

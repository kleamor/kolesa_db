-- Part 10: the pg_stat_statements module is installed with PostgreSQL 18.
-- ALTER SYSTEM writes this setting to postgresql.auto.conf.
ALTER SYSTEM SET shared_preload_libraries = 'pg_stat_statements';
-- Restart the Windows service postgresql-x64-18 as an administrator.
-- Then reconnect to kolesa_project_v2 and run:
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;
SELECT current_database() AS database_name, calls, total_exec_time,
       mean_exec_time, rows, query
FROM pg_stat_statements
WHERE dbid = (SELECT oid FROM pg_database WHERE datname=current_database())
ORDER BY total_exec_time DESC
LIMIT 10;

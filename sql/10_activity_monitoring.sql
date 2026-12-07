-- Part 10 configuration (already applied): a restart is required for this setting.
ALTER SYSTEM SET shared_preload_libraries = 'pg_stat_statements';

-- After the PostgreSQL service has restarted, run in kolesa_project_v2:
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;

-- Top project statements by total execution time.
SELECT current_database() AS database_name, calls, total_exec_time,
       mean_exec_time, rows, query
FROM pg_stat_statements
WHERE dbid = (SELECT oid FROM pg_database WHERE datname=current_database())
ORDER BY total_exec_time DESC
LIMIT 10;

-- A representative statement that queried the project listings.
SELECT calls, total_exec_time, mean_exec_time, rows, query
FROM pg_stat_statements
WHERE dbid = (SELECT oid FROM pg_database WHERE datname=current_database())
  AND query ILIKE '%kolesa.listings%'
ORDER BY total_exec_time DESC
LIMIT 1;

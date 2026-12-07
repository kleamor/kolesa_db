# Kolesa.kz educational PostgreSQL project

Authors: Конусов Шыңғыс and Нурмахан Арманжан. The records in this project are fictional and are not copied from Kolesa.kz.

## Contents

- `report/Kolesa_Project_Parts_0_6.docx`: complete submission with explanations, full SQL, ER diagram and evidence screenshots.
- `report/Kolesa_Project_Parts_0_6.pdf`: visually checked PDF copy of the 48-page Word report.
- `report/Kolesa_Main_Server_Migration.docx`: four-page migration protocol with pgAdmin screenshots and validation results.
- `sql/00_schema_seed.sql`: 13 normalized tables and at least three rows per table.
- `sql/01_exports.sql`: two CSV and two JSON exports by PostgreSQL `COPY`.
- `sql/02_window_part3.sql`: seven window-function queries.
- `sql/03_window_part4.sql`: eight frame and value-function queries.
- `sql/04_roles.sql`: two group roles and four user roles.
- `sql/05_privileges.sql`: table-level privileges.
- `sql/06_role_checks.sql`: allowed and denied actions with `SET ROLE`.
- `sql/07_server_validation.sql`: read-only checks of the installed server, table counts, and role privileges.
- `backups/kolesa_project_source.dump`: recoverable custom-format backup of the original isolated cluster.
- `exports/`: four generated data files.
- `evidence/`: query, result, Excel, role, privilege, and main-server migration screenshots embedded in the Word reports.
- `er_diagram.mmd`: editable Mermaid ER diagram source.

## Current installation (21 October 2026)

The completed database is installed on the computer's main PostgreSQL 18 Windows service, `postgresql-x64-18`, which starts automatically. Connect to host `127.0.0.1`, port `5432`, database `kolesa_project`, user `postgres`. In pgAdmin 4, expand `Servers > PostgreSQL 18 > Databases > kolesa_project` and open Query Tool. The project tables are in the `kolesa` schema. For a command-line connection, run `psql -h 127.0.0.1 -p 5432 -U postgres -d kolesa_project` from the PostgreSQL 18 `bin` directory and enter the existing server password when prompted. The password is not stored in this project.

The migration was validated against the original cluster: all 13 table row counts and the six project roles' key privileges matched. `SELECT current_database(), inet_server_port()` returned `kolesa_project` and `5432` on the main service. The temporary cluster on port `55432` is stopped; its data directory and backup are preserved for recovery. Do not rerun `sql/00_schema_seed.sql` in the live database: it intentionally drops and recreates the `kolesa` schema for a fresh installation. The sample LOGIN roles have NULL passwords, so only an administrator can use `SET ROLE` to demonstrate them until real passwords are assigned.

## Recreate the database

For a separate fresh installation only, create a PostgreSQL database named `kolesa_project` as an owner with permission to create roles, then run scripts `00`, `04`, and `05` in order; scripts `02`, `03`, `06`, and `07` are checks and analyses. In `sql/01_exports.sql`, change the four absolute output paths if the folder has moved. `COPY TO file` writes from the database server process, so that process must have permission to write the `exports` folder. The role demonstration requires `CREATEROLE` or a superuser. The sample LOGIN roles have null passwords; assign passwords outside the submitted SQL if they need real sign-in.

The Word report records the actual outputs observed under PostgreSQL 18. CSV exports were also opened in Microsoft Excel with comma selected as the delimiter. Some Excel regional settings initially show comma-delimited text in one column; use Data > Text to Columns > Delimited > Comma.

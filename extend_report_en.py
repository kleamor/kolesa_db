from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

ROOT=Path(r'C:\Users\ching\Documents\ExtendedDateBase\Kolesa_Project')
SRC=ROOT/'report'/'Kolesa_Project_Parts_0_6_EN_cursor_clean_v2.docx'
OUT=ROOT/'report'/'Kolesa_Project_Parts_0_11_EN_cursor_clean_v4.docx'
E=ROOT/'evidence'; SQL=ROOT/'sql'
doc=Document(SRC)
BLACK=RGBColor(0,0,0); FONT='Times New Roman'

def put_run(run,size=12,bold=False,font=FONT):
    run.font.name=font; run.font.size=Pt(size); run.font.color.rgb=BLACK; run.font.bold=bold
    run._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),font)

def addp(anchor,text,size=12,bold=False,align=None,keep=False):
    p=doc.add_paragraph(style='Normal')
    p.paragraph_format.space_after=Pt(5); p.paragraph_format.line_spacing=1.05
    if align is not None: p.alignment=align
    r=p.add_run(text); put_run(r,size,bold)
    p.paragraph_format.keep_with_next=keep
    anchor._p.addnext(p._p)
    return p

def addfig(anchor,file,caption):
    path=E/file
    if not path.exists(): raise FileNotFoundError(path)
    p=doc.add_paragraph(style='Normal'); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(2); p.paragraph_format.space_after=Pt(1)
    p.paragraph_format.keep_with_next=True
    p.add_run().add_picture(str(path),width=Inches(6.05))
    anchor._p.addnext(p._p)
    c=doc.add_paragraph(style='Normal'); c.alignment=WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_after=Pt(7)
    put_run(c.add_run(caption),9)
    p._p.addnext(c._p)
    return c

def exact(text):
    return next(p for p in doc.paragraphs if p.text.strip()==text)

# Extend the supplied contents list for the additional requested parts.
toc=exact('Part 6. Privileges')
for label in [
    'Part 7. Transactions','Part 8. Indexes','Part 9. System Catalogs and Information Functions',
    'Part 10. Database Activity Monitoring','Part 11. Backup and Recovery']:
    toc=addp(toc,label,12)

# Add all remaining sections after Part 6 and before the conclusion.
a=exact('Figure. Final effective privilege matrix for groups and users')
a=addp(a,'Part 7. Transactions',12,True)
a=addp(a,'A vehicle sale is a single logical operation: the listing status must change to sold and the corresponding sales row must be recorded together. The transaction uses BEGIN and COMMIT so both changes succeed atomically. If an error occurs before COMMIT, PostgreSQL rolls back both changes. The demonstration sold listing 1 to buyer 2 for KZT 10,000,000 and assigned sale_id 7. A verification query confirmed the listing and sales row after commit.',12)
a=addfig(a,'p7_transaction_query.png','Figure. Part 7: transaction SQL in pgAdmin 4')
a=addfig(a,'p7_transaction_output.png','Figure. Part 7: committed sale and linked listing result')

a=addp(a,'Part 8. Indexes and EXPLAIN ANALYZE',12,True)
a=addp(a,'Five project queries were tested before and after creating suitable B-tree indexes. Each cycle shows the SELECT result, the EXPLAIN ANALYZE plan before the index, the CREATE INDEX result, and the plan after the index. The database is intentionally small: the relevant tables contain 7–18 rows. PostgreSQL chose sequential scans both before and after indexing because reading these small tables directly is cheaper. The measured top-node execution times (milliseconds) were Q1 0.082–0.083 / 0.032–0.033; Q2 0.042 / 0.125–0.126; Q3 0.023 / 0.111–0.113; Q4 0.048 / 0.026–0.028; Q5 0.170–0.171 / 0.106–0.107. The results vary at this scale and do not show a consistent index speedup. The indexes are appropriate candidates for larger production-like tables, where selectivity and row counts can make index scans worthwhile.',12)
q8=[
    ('Active listings filtered by city and price range','p8_q1_select_result.png','p8_q1_before.png','p8_q1_create_index.png','p8_q1_after.png','idx_listings_active_city_price'),
    ('New inquiries for a buyer, ordered by inquiry date','p8_q2_select_result.png','p8_q2_before.png','p8_q2_create_index.png','p8_q2_after.png','idx_inquiries_new_buyer_date'),
    ('Completed sales since October 2026','p8_q3_select_result.png','p8_q3_before.png','p8_q3_create_index.png','p8_q3_after.png','idx_sales_sold_at'),
    ('Newer vehicles with lower mileage','p8_q4_select_result.png','p8_q4_before.png','p8_q4_create_index.png','p8_q4_after.png','idx_vehicles_year_mileage'),
    ('Recent active listings ordered by publication date','p8_q5_select_result.png','p8_q5_before.png','p8_q5_create_index.png','p8_q5_after.png','idx_listings_active_posted_at'),
]
for i,(desc,result,before,created,after,idx) in enumerate(q8,1):
    a=addp(a,f'Query {i}. {desc}. Index: {idx}. Both plans used Seq Scan on the small table.',12,keep=True)
    a=addfig(a,result,f'Figure. Part 8, query {i}: SELECT result')
    a=addfig(a,before,f'Figure. Part 8, query {i}: EXPLAIN ANALYZE before index creation')
    a=addfig(a,created,f'Figure. Part 8, query {i}: CREATE INDEX result')
    a=addfig(a,after,f'Figure. Part 8, query {i}: EXPLAIN ANALYZE after index creation')

a=addp(a,'Part 9. System Catalogs and Information Functions',12,True)
a=addp(a,'System information functions returned PostgreSQL 18.4, current user postgres, and database kolesa_project_v2. The pg_roles catalog listed six project roles: two NOLOGIN group roles and four LOGIN user roles. pg_auth_members returned four memberships with INHERIT TRUE and SET TRUE. Effective privilege checks confirmed that all six roles can read listings, catalog roles can update listings and vehicles, and support roles can update inquiries and sales. information_schema.tables returned all 13 project tables. The NOT NULL query grouped mandatory columns by table. The pg_constraint query returned 48 primary key, foreign key, unique, and CHECK constraints; PostgreSQL 18 exposes NOT NULL constraints separately, so those were reported in the preceding query.',12)
q9=[
('PostgreSQL version','p9_q1_version.png'),('Current session and login user','p9_q2_user.png'),
('Current database and catalog','p9_q3_database.png'),('Project role attributes from pg_roles','p9_q4_roles.png'),
('Role memberships from pg_auth_members','p9_q5_memberships.png'),('Effective table privileges','p9_q5_privileges.png'),
('All project tables','p9_q6_tables.png'),('NOT NULL attributes grouped by table','p9_q7_not_null.png'),
('Primary key, foreign key, unique, and CHECK constraints','p9_q8_constraints.png')]
for title,file in q9:
    a=addp(a,title+'.',12,keep=True)
    a=addfig(a,file,'Figure. Part 9: '+title+' query and pgAdmin result')

a=addp(a,'Part 10. Database Activity Monitoring',12,True)
a=addp(a,'The pg_stat_statements extension (version 1.12) is available on this PostgreSQL 18 installation. Initially, shared_preload_libraries was empty, so ALTER SYSTEM SET shared_preload_libraries = pg_stat_statements was applied successfully. The Windows service postgresql-x64-18 was then restarted successfully with administrator privileges, and pgAdmin reconnected to the persistent database. CREATE EXTENSION IF NOT EXISTS pg_stat_statements completed. The verification query returned pg_stat_statements version 1.12 and showed it loaded through shared_preload_libraries. The monitoring query returned 9 tracked statement records for kolesa_project_v2, including call counts, total execution time, and row counts. These timings document the local demonstration workload; the small sample database is not a production performance benchmark.',12)
a=addfig(a,'p10_shared_preload_setting.png','Figure. Part 10: shared_preload_libraries before configuration')
a=addfig(a,'p10_extension_availability.png','Figure. Part 10: pg_stat_statements extension availability')
a=addfig(a,'p10_enable_pg_stat_statements.png','Figure. Part 10: ALTER SYSTEM setting applied successfully; restart required')
a=addfig(a,'p10_runtime_check_error.png','Figure. Part 10: current runtime check confirms pg_stat_statements is loaded')
a=addfig(a,'p10_monitoring_query.png','Figure. Part 10: SQL used to enable and query statement statistics')
a=addfig(a,'p10_monitoring_output.png','Figure. Part 10: pg_stat_statements returned nine tracked statements')
a=addfig(a,'p10_extension_verification.png','Figure. Part 10: extension version 1.12 and preload configuration verified')

a=addp(a,'Part 11. Backup and Recovery',12,True)
a=addp(a,'A Custom-format backup of kolesa_project_v2 was created in pgAdmin 4 at Kolesa_Project/backups/kolesa_project_v2_part11.backup (about 31 KB). In the Backup Data Options tab, Pre-data, Data, and Post-data were explicitly selected. These sections include the schema definitions, table rows, and post-data objects such as indexes and constraints. A separate empty database, kolesa_project_v2_restore_check, was created and used as the restore target, leaving the source database unchanged.',12)
a=addfig(a,'p11_backup_general.png','Figure. Part 11: Custom backup format and output file')
a=addfig(a,'p11_backup_data_options.png','Figure. Part 11: selected Pre-data, Data, and Post-data backup sections')
a=addfig(a,'p11_backup_completed.png','Figure. Part 11: pgAdmin reports backup process completed')
a=addfig(a,'p11_create_restore_database.png','Figure. Part 11: creation of a separate restore-check database')
a=addfig(a,'p11_restore_general.png','Figure. Part 11: restore archive and target database')
a=addfig(a,'p11_restore_data_options.png','Figure. Part 11: restore section settings; all sections included by default')
a=addfig(a,'p11_restore_started.png','Figure. Part 11: restore process status in pgAdmin')
a=addfig(a,'p11_restore_completed.png','Figure. Part 11: pgAdmin reports restore process completed')
a=addp(a,'The restored database was checked against the source using the same 13-table row-count query. Both databases contain 8 app_users, 4 body_types, 5 brands, 6 cities, 12 favorites, 4 fuel_types, 12 inquiries, 18 listing_photos, 18 listings, 12 models, 7 sales, 3 transmissions, and 18 vehicles. The verification query also found listing 1 with status sold and sale 7 for buyer 2 at KZT 10,000,000 in the restored copy. The object list and sample content therefore match the source backup.',12)
a=addfig(a,'p11_original_table_counts.png','Figure. Part 11: table counts in the original database')
a=addfig(a,'p11_restore_table_counts.png','Figure. Part 11: matching table counts in the restored database')
a=addfig(a,'p11_restore_sample_sale.png','Figure. Part 11: matching sale and listing content after restore')

# Update conclusion to accurately describe the remaining administrator-only restart step.
con=exact('The persistent PostgreSQL 18 database contains a linked Kolesa.kz schema with 13 tables and 18 listings. The schema and data were validated; two CSV and two JSON exports were created; 15 window queries were completed; group roles were configured; and the access matrix was verified. The report includes all SQL and authentic pgAdmin screenshots. Future work could add listing search and filters, change auditing, backups, and user authentication with individual passwords.')
con.clear(); put_run(con.add_run('The project covers database design, CSV/JSON exports, window functions, role security, transactions, index analysis, system catalogs, activity monitoring, and verified backup and recovery for the Kolesa.kz database. Parts 0–11 are complete. The pg_stat_statements extension is loaded, its version and configuration are verified, and the monitoring query returned live statement statistics. The report preserves the executed SQL and pgAdmin screenshots for each part, including the service restart and successful recovery from the initial preload error.'),12)

# Add sources for the remaining lecture topics.
ref=exact('6. PostgreSQL 18. SET ROLE. https://www.postgresql.org/docs/18/sql-set-role.html.')
for text in [
    '7. Advanced Database Theory. Lectures 7–11: Transactions, Indexes, System Catalogs, Activity Monitoring, Backup and Recovery.',
    '8. PostgreSQL 18 documentation: Transactions, CREATE INDEX, System Information Functions, pg_stat_statements, pg_dump, and pg_restore.'
]: ref=addp(ref,text,12)

# Append exact source files for the new project parts.
last=doc.paragraphs[-1]
heading=doc.add_paragraph(style='Normal'); heading.paragraph_format.page_break_before=True
put_run(heading.add_run('ADDITIONAL SQL SCRIPTS. PARTS 7–11'),16,True)
last._p.addnext(heading._p); last=heading
for name in ['07_transaction.sql','08_indexes.sql','09_catalogs.sql','10_enable_and_query_pg_stat_statements.sql','11_restore_verification.sql']:
    h=doc.add_paragraph(style='Normal'); h.paragraph_format.page_break_before=True
    put_run(h.add_run(name),13,True); last._p.addnext(h._p); last=h
    for line in (SQL/name).read_text(encoding='utf-8-sig').splitlines():
        p=doc.add_paragraph(style='Normal'); p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.0
        put_run(p.add_run(line or ' '),7.5,font='Consolas'); last._p.addnext(p._p); last=p

for section in doc.sections:
    for fp in section.footer.paragraphs: fp.clear()
props=doc.core_properties
props.title='Kolesa.kz Database Project. Parts 0–11'
props.author='Shyngys Konusov; Armanzhan Nurmakhan'
props.last_modified_by=props.author
props.subject='PostgreSQL project for Advanced Database Theory'
props.comments=''
doc.save(OUT)
print(OUT)
print('paragraphs',len(doc.paragraphs),'images',len(doc.inline_shapes),'sections',len(doc.sections))



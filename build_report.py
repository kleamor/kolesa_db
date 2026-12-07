from pathlib import Path
from PIL import Image
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
SQL = ROOT / 'sql'
EVIDENCE = ROOT / 'evidence'
OUT = ROOT / 'report' / 'Kolesa_Project_Parts_0_6.docx'

doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Inches(11.69), Inches(8.27)
sec.top_margin = Inches(.50)
sec.bottom_margin = Inches(.45)
sec.left_margin = Inches(.65)
sec.right_margin = Inches(.65)
sec.header_distance = Inches(.25)
sec.footer_distance = Inches(.23)

styles = doc.styles
for name in ['Normal','Title','Heading 1','Heading 2','Heading 3']:
    s = styles[name]
    s.font.name = 'Arial'
    s.font.color.rgb = RGBColor(0,0,0)
styles['Normal'].font.size = Pt(10)
styles['Normal'].paragraph_format.space_after = Pt(5)
styles['Normal'].paragraph_format.line_spacing = 1.12
styles['Title'].font.size = Pt(23)
styles['Title'].font.bold = True
styles['Title'].paragraph_format.space_after = Pt(13)
styles['Heading 1'].font.size = Pt(17)
styles['Heading 1'].paragraph_format.space_before = Pt(13)
styles['Heading 1'].paragraph_format.space_after = Pt(6)
styles['Heading 2'].font.size = Pt(12)
styles['Heading 2'].paragraph_format.space_before = Pt(9)
styles['Heading 2'].paragraph_format.space_after = Pt(4)
styles['Heading 3'].font.size = Pt(10)
styles['Heading 3'].paragraph_format.space_before = Pt(6)
styles['Heading 3'].paragraph_format.space_after = Pt(3)

def para(text='', style=None, bold_lead=None):
    p=doc.add_paragraph(style=style)
    if bold_lead:
        p.add_run(bold_lead).bold=True
    p.add_run(text)
    return p

def heading(text, level=1):
    return doc.add_heading(text, level=level)

def shade(cell, color):
    tcPr=cell._tc.get_or_add_tcPr()
    shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),color); tcPr.append(shd)

def borders(cell):
    tcPr=cell._tc.get_or_add_tcPr()
    bd=OxmlElement('w:tcBorders')
    for side in ('top','left','bottom','right'):
        e=OxmlElement('w:'+side); e.set(qn('w:val'),'single'); e.set(qn('w:color'),'D9D9D9'); e.set(qn('w:sz'),'4'); bd.append(e)
    tcPr.append(bd)

def table(headers, rows, widths=None):
    t=doc.add_table(rows=1, cols=len(headers))
    t.alignment=WD_TABLE_ALIGNMENT.CENTER
    t.autofit=False
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; c.text=h; shade(c,'DCEAF5'); borders(c)
        c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p in c.paragraphs:
            for r in p.runs: r.font.bold=True; r.font.size=Pt(9)
    for j,row in enumerate(rows):
        cells=t.add_row().cells
        for i,value in enumerate(row):
            c=cells[i]; c.text=str(value); borders(c)
            c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            if j%2: shade(c,'F6F9FC')
            for p in c.paragraphs:
                p.paragraph_format.space_after=Pt(0)
                for r in p.runs: r.font.size=Pt(9)
    if widths:
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width=Inches(w)
    doc.add_paragraph().paragraph_format.space_after=Pt(1)
    return t

def picture(name, max_width=9.85, max_height=6.30):
    f=EVIDENCE/name
    w,h=Image.open(f).size
    width=min(max_width, max_height*w/h)
    p=doc.add_paragraph()
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after=Pt(0)
    r=p.add_run(); r.add_picture(str(f), width=Inches(width))
    return p

def new_page():
    doc.add_page_break()

def code_file(name):
    heading(name.replace('_',' ').replace('.sql',''),2)
    p=doc.add_paragraph()
    p.paragraph_format.space_after=Pt(2)
    p.add_run(f'Complete executable SQL from sql/{name}').italic=True
    source=(SQL/name).read_text(encoding='utf-8')
    for line in source.splitlines():
        p=doc.add_paragraph()
        p.paragraph_format.space_after=Pt(0)
        p.paragraph_format.line_spacing=1.0
        r=p.add_run(line or ' ')
        r.font.name='Consolas'; r.font.size=Pt(7.2); r.font.color.rgb=RGBColor(25,35,45)

footer=sec.footer.paragraphs[0]
footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
footer.add_run('Kolesa.kz PostgreSQL project  |  ')
fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); footer._p.append(fld)
for r in footer.runs: r.font.size=Pt(8); r.font.color.rgb=RGBColor(80,95,110)

p=doc.add_paragraph(style='Title')
p.add_run('Kolesa kz PostgreSQL Database Project Parts 0 to 6')
para('Authors  Конусов Шыңғыс and Нурмахан Арманжан')
para('20 October 2026  |  Advanced Database Theory  |  Two student team')
heading('Project overview')
para('We designed and executed a PostgreSQL database for an educational vehicle marketplace modeled on the public car listing workflow of Kolesa.kz. The project contains 13 tables in third normal form, 18 vehicle listings, two CSV exports, two JSON exports, 15 window function queries, two group roles, four member roles, and tested table privileges. Every record involving a person, vehicle, listing, inquiry, or sale is fictional.')
para('The SQL scripts and exports are included alongside this report. Screenshots were made from real output of the local PostgreSQL 18 database. The two CSV files were also opened and checked in Microsoft Excel with comma selected as the delimiter.')
table(['Requirement','Evidence in this report'],[
    ('Part 0','Subject area, ER diagram, 3NF, 13 populated tables, full schema and INSERT SQL, access groups, threats'),
    ('Parts 1 and 2','Two CSV and two JSON COPY exports, previews, Excel verification'),
    ('Parts 3 and 4','Seven and eight different window function queries with explanations and screenshots'),
    ('Parts 5 and 6','Two group roles, four members, GRANT statements, and SET ROLE privilege checks'),
],[2.0,8.2])

new_page(); heading('Part 0 Subject area and database design')
para('Kolesa.kz displays vehicle advertisements with searchable attributes such as brand, model, city, price, year, fuel, and transmission. Our database represents a simplified listing process: users advertise vehicles, visitors save listings and send inquiries, photos belong to listings, and a completed sale closes one listing. The public website was used only to identify the subject area and common filter fields; all project data was invented for this assignment.')
heading('Third normal form',2)
para('Each table has atomic columns and a primary key. Lookup facts appear once: a model belongs to a brand, and body type, fuel type, transmission, and city are separate relations. Vehicle specifications depend on vehicle_id, while asking price, city, seller, date, and status depend on listing_id. Buyer inquiries, favorites, photos, and sales are separate events rather than repeated columns in a listing row. Nonkey attributes do not depend on other nonkey attributes in their own table. Foreign keys preserve relationships without duplicating brand or seller details in listings.')
heading('Tables and sample row counts',2)
table(['Table','Purpose','Rows'],[
('cities','City and region lookup',6),('brands','Vehicle manufacturers',5),('models','Brand specific models',12),
('body_types','Body classification',4),('fuel_types','Fuel classification',4),('transmissions','Transmission classification',3),
('app_users','Seller and buyer accounts',8),('vehicles','Vehicle specifications',18),('listings','Advertisements',18),
('listing_photos','Image references',18),('favorites','Saved advertisements',12),('inquiries','Buyer questions',12),('sales','Completed sales',6)
],[2.15,7.25,.8])

new_page(); heading('Part 0 Entity relationship diagram')
para('Crow foot symbols show one to many relationships. A listing may have zero or one sale because sales.listing_id is unique. Primary and foreign key fields are marked in each entity.')
picture('p0_er_diagram.png',max_width=10.15,max_height=5.85)

new_page(); heading('Part 0 Population evidence')
para('The schema script created every table and inserted at least three rows. The screenshot queries the live database for row counts; the complete CREATE TABLE and INSERT statements appear in Appendix A.')
picture('p0_table_counts.png',max_width=9.35,max_height=6.15)

new_page(); heading('Part 0 User groups and table rights')
para('Catalog editors maintain vehicle specifications and advertising content. Support operators manage customer inquiries and completed sales. Both groups can read the remaining tables; neither group receives database administrator rights.')
table(['Group','Read and write','Read only'],[
('Catalog editors','vehicles, listings, listing_photos','cities, brands, models, body_types, fuel_types, transmissions, app_users, favorites, inquiries, sales'),
('Support operators','inquiries, sales','cities, brands, models, body_types, fuel_types, transmissions, app_users, vehicles, listings, listing_photos, favorites'),
],[1.55,3.0,5.65])
heading('Threats and countermeasures',2)
table(['Threat to the marketplace database','Countermeasure'],[
('An unauthorized user reads contact or inquiry data','Grant table access only to named roles, require authentication, encrypt connections, and review access logs.'),
('An attacker alters a price or posts fraudulent listings','Use parameterized SQL, least privilege, validation constraints, moderation, and an audit log.'),
('Accidental deletion or operator error damages data','Use transactions, tested backups, point in time recovery, and limited DELETE grants.'),
('Server failure makes listings unavailable','Monitor the server, maintain backups, and rehearse restoration to a separate instance.'),
('Exported files disclose more data than required','Export only selected fields, restrict COPY file permissions, and avoid real personal data in demonstrations.'),
],[4.15,6.05])
para('These examples follow the confidentiality, integrity, and availability risks introduced in Lecture 1. The assignment data is synthetic, so no real Kolesa.kz user data is disclosed.')

new_page(); heading('Part 1 PostgreSQL CSV exports')
para('For a two student team, we exported two different query results with COPY. The first selects active listings in Almaty and Astana within a price interval, ordered by price. The second groups listings by brand and calculates count, average, minimum, and maximum price. The exact COPY statements appear in Appendix B.')
table(['Export','Filters and grouping','Rows'],[
('active_city_listings.csv','status, IN for cities, BETWEEN for prices, ORDER BY',8),
('brand_summary.csv','GROUP BY brand, HAVING count >= 2, ORDER BY',5),
],[2.6,6.6,1.0])
picture('p1_csv_1.png',max_width=9.45,max_height=4.55)

new_page(); heading('Part 1 First CSV query: complete COPY statement')
para('This is the exact executable SQL that produced active_city_listings.csv. The corresponding eight-row result is shown on the preceding page.')
picture('p1_csv_1_sql.png',max_width=10.1,max_height=5.85)

new_page(); heading('Part 1 Second CSV export')
para('PostgreSQL produced eight data rows in the first file and five in the second. The second screenshot displays the five-row brand summary returned by the database.')
picture('p1_csv_2.png',max_width=9.2,max_height=4.8)

new_page(); heading('Part 1 Second CSV query: complete COPY statement')
para('The second executable query groups advertisements by brand and exports five summary rows. The full text is also preserved in Appendix B.')
picture('p1_csv_2_sql.png',max_width=10.1,max_height=5.85)

new_page(); heading('Part 1 First Excel verification')
para('Microsoft Excel displayed the expected eight records and separate columns after Text to Columns used comma as the delimiter.')
picture('p1_excel_csv_1.png',max_width=9.6,max_height=5.5)

new_page(); heading('Part 1 Second Excel verification')
para('The second CSV was opened in Excel and shows five brand summary records. The two actual Excel screenshots are included because the assignment asks for Excel verification, not only a CSV parser check.')
picture('p1_excel_csv_2.png',max_width=10.0,max_height=5.7)

new_page(); heading('Part 2 PostgreSQL JSON exports')
para('Two COPY statements convert relational query rows to JSON arrays. The first contains six active Toyota and Hyundai advertisements; the second contains six completed sales. Both files parse as valid JSON documents. The queries exclude personal contact details.')
table(['JSON document','Records','Content'],[
('active_toyota_hyundai.json',6,'Listing, model, city, year, mileage, asking price'),
('sold_listings.json',6,'Sale date, model, city, asking price, sale price'),
],[3.2,1.0,6.0])
picture('p2_json_1.png',max_width=9.4,max_height=4.7)

new_page(); heading('Part 2 First JSON query: complete COPY statement')
para('The query builds one JSON array from the filtered relational rows. The six exported objects are stored in active_toyota_hyundai.json.')
picture('p2_json_1_sql.png',max_width=10.1,max_height=5.85)

new_page(); heading('Part 2 Completed sales JSON')
para('The screenshot shows the row shaped source of the JSON array. The exported file itself is included in the project folder, and the full SQL appears in Appendix B.')
picture('p2_json_2.png',max_width=9.6,max_height=5.8)

new_page(); heading('Part 2 Second JSON query: complete COPY statement')
para('The second JSON export contains six completed sales. Its ordered row source and exact COPY command are shown separately for readability.')
picture('p2_json_2_sql.png',max_width=10.1,max_height=5.85)

part3=[
('Overall average price','AVG OVER without a partition leaves 18 rows visible while repeating the overall average of 10,738,889 KZT.'),
('Average price by city','PARTITION BY city calculates a separate average for each city without GROUP BY collapsing the listings.'),
('Cumulative asking value by brand','PARTITION BY brand and ORDER BY posting date calculate an accumulated asking price for each brand.'),
('Rank within a brand','RANK assigns price positions inside a brand and would leave a gap after tied values.'),
('Dense rank within a city','DENSE_RANK assigns price positions inside each city without gaps after ties.'),
('Recent listing number by city','ROW_NUMBER gives each listing a unique position in reverse posting order within its city.'),
('Market price quartile','NTILE(4) places 18 listings into four ordered price buckets of nearly equal size.'),
]
for i,(name,meaning) in enumerate(part3,1):
    new_page(); heading(f'Part 3 Query {i} {name}')
    para(meaning)
    picture(f'p3_q{i:02d}.png',max_width=9.7,max_height=6.27)

part4=[
('Running listing count','An explicit ROWS frame counts listings from the first row through the current row in each city.'),
('Three row moving average','ROWS BETWEEN 2 PRECEDING AND CURRENT ROW averages the current and up to two earlier brand listings.'),
('Nearby price count','RANGE looks at asking prices within one million KZT below the current price. It is value based rather than row based.'),
('Previous brand price','LAG reads the previous listing price in brand posting order; the first row has no predecessor.'),
('Next city price','LEAD reads the next listing price in city posting order; the last row has no successor.'),
('Brand minimum price','FIRST_VALUE with a complete frame repeats the cheapest price for each brand.'),
('Brand maximum price','LAST_VALUE uses UNBOUNDED FOLLOWING so it returns the brand maximum rather than the current row value.'),
('Second cheapest city price','NTH_VALUE returns the second lowest city price; a city with one listing correctly yields NULL.'),
]
for i,(name,meaning) in enumerate(part4,1):
    new_page(); heading(f'Part 4 Query {i} {name}')
    para(meaning)
    picture(f'p4_q{i:02d}.png',max_width=9.7,max_height=6.24)

new_page(); heading('Part 5 PostgreSQL group and user roles')
para('We created two NOLOGIN group roles. kolesa_catalog_editor has INHERIT and kolesa_support_operator has NOINHERIT, so their role properties differ. Four LOGIN user roles, two per group, have null passwords for this self contained demonstration. Membership was granted with INHERIT TRUE and SET TRUE. A real deployment must assign individual credentials and tighter operational controls.')
picture('p5_roles.png',max_width=9.35,max_height=4.5)

new_page(); heading('Part 5 Role membership result')
para('The catalog group contains kolesa_editor_1 and kolesa_editor_2. The support group contains kolesa_support_1 and kolesa_support_2. The creation script returned six CREATE ROLE messages and two GRANT ROLE messages.')
picture('p5_membership.png',max_width=9.5,max_height=5.5)

new_page(); heading('Part 6 Grants and effective privileges')
para('Both groups received USAGE on the schema and SELECT on all 13 tables. Catalog editors additionally received INSERT, UPDATE, and DELETE on vehicles, listings, and listing_photos. Support operators received those write privileges on inquiries and sales. The full GRANT and SET ROLE scripts appear in Appendix C.')
picture('p6_grants.png',max_width=9.5,max_height=5.95)

new_page(); heading('Part 6 SET ROLE checks')
para('When the current role is catalog editor, UPDATE on listings is true and UPDATE on inquiries is false. Support operator has the opposite operational scope: it can update inquiries but cannot update vehicles. Allowed UPDATE statements were rolled back. Attempts to update the read only table raised the expected insufficient privilege notice.')
picture('p6_set_role_catalog.png',max_width=8.6,max_height=3.0)
picture('p6_set_role_support.png',max_width=8.6,max_height=3.0)

new_page(); heading('Part 6 Member inheritance check')
para('SET ROLE kolesa_editor_1 confirms that a member inherits catalog UPDATE permissions and does not receive sales UPDATE permissions. The same check in sql/06_role_checks.sql confirmed kolesa_support_1 inherits sales UPDATE but not listings UPDATE.')
picture('p6_set_role_member.png',max_width=9.3,max_height=5.5)

new_page(); heading('Sources and reproducibility')
para('Subject area: Kolesa.kz, Car listings in Kazakhstan, https://kolesa.kz/cars/ (accessed 20 October 2026).')
para('Course materials: Project Parts 0 to 6 and Lectures 1 to 6 supplied with the assignment. Lecture 1 informed the threat analysis; Lectures 1 and 2 informed COPY exports; Lectures 3 and 4 informed window functions; Lectures 5 and 6 informed roles and privileges.')
para('PostgreSQL documentation: COPY, https://www.postgresql.org/docs/18/sql-copy.html; Database Roles, https://www.postgresql.org/docs/18/user-manag.html; SET ROLE, https://www.postgresql.org/docs/current/sql-set-role.html (accessed 20 October 2026).')
para('To reproduce this project, create a fresh database, run scripts 00 through 06 in numeric order, and adjust the absolute export paths in script 01. The original SQL files and four exported documents are submitted with this report.')

new_page(); heading('Appendix A Complete schema and sample data')
code_file('00_schema_seed.sql')
new_page(); heading('Appendix B Complete export and analysis SQL')
for j,name in enumerate(['01_exports.sql','02_window_part3.sql','03_window_part4.sql']):
    if j: new_page()
    code_file(name)
new_page(); heading('Appendix C Complete role and privilege SQL')
for j,name in enumerate(['04_roles.sql','05_privileges.sql','06_role_checks.sql']):
    if j: new_page()
    code_file(name)

doc.core_properties.title='Kolesa kz PostgreSQL Database Project Parts 0 to 6'
doc.core_properties.author='Конусов Шыңғыс; Нурмахан Арманжан'
OUT.parent.mkdir(parents=True,exist_ok=True)
doc.save(OUT)
print(OUT)

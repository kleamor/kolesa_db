from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
import re

ROOT = Path(r'C:\Users\ching\Documents\ExtendedDateBase\Kolesa_Project')
SRC = ROOT / 'report' / 'Kolesa_Project_Parts_0_6_RU_Final.docx'
OUT = ROOT / 'report' / 'Kolesa_Project_Parts_0_6_EN.docx'
doc = Document(SRC)

# Paragraph positions refer to the verified Russian report. SQL source in the appendix is kept exact.
translations = {
0:'Faculty of Digital Technologies, Creative Industries and Business',
1:'Department of Computer Engineering',
12:'PROJECT', 14:'Course: Advanced Database Theory',
15:'Topic: Kolesa.kz Automotive Listings Database',
22:'Prepared by:', 23:'Shyngys Konusov', 24:'Armanzhan Nurmakhan',
25:'Group: not specified', 35:'Almaty, 2026',
36:'CONTENTS', 38:'INTRODUCTION', 40:'DATABASE IMPLEMENTATION',
41:'Part 0. Database Design', 42:'Part 1. CSV Export',
43:'Part 2. JSON Export', 44:'Part 3. Window Functions',
45:'Part 4. Window Frames and Offset Functions', 46:'Part 5. Roles',
47:'Part 6. Privileges', 49:'CONCLUSION', 50:'REFERENCES',
67:'INTRODUCTION',
68:'Kolesa.kz is a major automotive listings platform where buyers search for vehicles by make, model, city, year, price, and technical specifications. Such a platform needs to store listings without duplicating reference data, link vehicles to sellers, track buyer inquiries, and record completed sales. This project implements a relational PostgreSQL database for an educational model of this service. All users, vehicles, prices, inquiries, and sales in the database are fictional.',
95:'DATABASE IMPLEMENTATION',
98:'Part 0. Domain and Database Structure',
99:'The kolesa_project_v2 database runs on a persistent local PostgreSQL 18 instance. The kolesa schema contains 13 related tables: cities (6 rows), brands (5), models (12), body_types (4), fuel_types (4), transmissions (3), app_users (8), vehicles (18), listings (18), listing_photos (18), favorites (12), inquiries (12), and sales (6). Each table has a primary key, and foreign keys link listings to vehicles, cities, and users.',
100:'The structure is normalized to the third normal form. Reference values for makes, models, body styles, fuel types, transmissions, and cities are stored separately. Vehicle specifications depend on vehicle_id, listing attributes depend on listing_id, and favorites, photos, inquiries, and sales are stored as separate relations. This reduces duplication and lets foreign key constraints enforce relationships.',
102:'Figure. Kolesa.kz database ER diagram',
103:'A system catalog query counted rows in all 13 tables. The screenshot shows the query and the first result rows; the pgAdmin status bar confirms that 13 tables were found.',
105:'Figure. Table and row-count validation in pgAdmin 4',
106:'Part 1. CSV Export',
107:'Two CSV exports were prepared for the two-person team. The first selects active listings in Almaty and Astana priced from 6 to 15 million tenge and sorts them by price. The server returned COPY 8; the file contains eight data rows. The second groups listings by make, calculates counts and prices, and keeps groups with at least two listings. The server returned COPY 5. The files are saved in the project exports folder.',
108:'Export 1. Active listings in two cities within the specified price range. Server result: COPY 8.',
110:'Figure. CSV export of active listings, result COPY 8',
111:'Export 2. Make summary using COUNT, AVG, MIN, MAX, and HAVING. Server result: COPY 5.',
113:'Figure. Summary CSV export by make, result COPY 5',
114:'Part 2. JSON Export',
115:'Two ordered JSON arrays were generated. The first contains six active Toyota and Hyundai listings with city, year, mileage, and price. The second contains six completed sales with sale date, make, model, city, listing price, and sale price. PostgreSQL confirmed each export with COPY 1. The JSON files are saved in exports and contain only fields needed for analysis.',
116:'Export 1. Active Toyota and Hyundai listings converted to a JSON array. Result: COPY 1.',
118:'Figure. JSON export of active Toyota and Hyundai listings, result COPY 1',
119:'Export 2. Completed sales sorted by sale date and converted to a JSON array. Result: COPY 1.',
121:'Figure. JSON export of completed sales, result COPY 1',
122:'Part 3. Window Functions',
123:'Seven window-function queries were completed. They return the original listings with an added average, running total, rank, row number, or price bucket. Each query was run separately in pgAdmin 4; its SQL and tabular result are shown in the screenshot.',
124:'Query 1. Average price of all listings. AVG(asking_price_kzt) OVER () repeats the overall average for every row; the result contains 18 listings.',
126:'Figure. Part 3, query 1: SQL and pgAdmin result',
127:'Query 2. Average price by city. PARTITION BY city_id calculates a separate average for each city while retaining every listing.',
129:'Figure. Part 3, query 2: SQL and pgAdmin result',
130:'Query 3. Running total by make. SUM with PARTITION BY brand_id and date ordering shows the cumulative listing value for each make.',
132:'Figure. Part 3, query 3: SQL and pgAdmin result',
133:'Query 4. Price rank within each make. RANK assigns positions by price; tied values can cause the next rank to be skipped.',
135:'Figure. Part 3, query 4: SQL and pgAdmin result',
136:'Query 5. Dense price rank within each city. DENSE_RANK ranks listings by price without gaps after ties.',
138:'Figure. Part 3, query 5: SQL and pgAdmin result',
139:'Query 6. Listing sequence by recency within each city. ROW_NUMBER orders listings by descending publication date and unique listing_id.',
141:'Figure. Part 3, query 6: SQL and pgAdmin result',
142:'Query 7. Four price buckets. NTILE(4) distributes 18 listings into four nearly equal groups ordered by price.',
144:'Figure. Part 3, query 7: SQL and pgAdmin result',
145:'Part 4. Window Frames and Offset Functions',
146:'Part 4 tests eight ways to define a window frame and read neighboring values. ROWS counts physical rows, while RANGE uses a price-value range. LAG and LEAD return the previous and next prices; value functions find the minimum, maximum, and second value across the full window.',
147:'Query 1. Running listing count in each city. An explicit ROWS frame from the start of the window to the current row increases the count with each record.',
149:'Figure. Part 4, query 1: SQL and pgAdmin result',
150:'Query 2. Three-row moving average. ROWS BETWEEN 2 PRECEDING AND CURRENT ROW averages the current price and up to two preceding listings of the make.',
152:'Figure. Part 4, query 2: SQL and pgAdmin result',
153:'Query 3. Count of nearby prices. RANGE counts listings priced within one million tenge below the current price.',
155:'Figure. Part 4, query 3: SQL and pgAdmin result',
156:'Query 4. Previous price for the make. LAG returns the price of the previous listing for the make by publication time; the first row has NULL.',
158:'Figure. Part 4, query 4: SQL and pgAdmin result',
159:'Query 5. Next price in the city. LEAD returns the next listing price in the city by publication time; the last row has no next value.',
161:'Figure. Part 4, query 5: SQL and pgAdmin result',
162:'Query 6. Minimum price for the make. FIRST_VALUE with a full frame repeats the minimum price for the make on every listing.',
164:'Figure. Part 4, query 6: SQL and pgAdmin result',
165:'Query 7. Maximum price for the make. LAST_VALUE with UNBOUNDED FOLLOWING finds the maximum across the full group, not only up to the current row.',
167:'Figure. Part 4, query 7: SQL and pgAdmin result',
168:'Query 8. Second-lowest price in the city. NTH_VALUE with a full window returns the second price in ascending order; the result contains 18 listings.',
170:'Figure. Part 4, query 8: SQL and pgAdmin result',
171:'Part 5. Roles',
172:'The project uses two group roles: kolesa_catalog_editor (NOLOGIN, INHERIT) and kolesa_support_operator (NOLOGIN, NOINHERIT). Four user roles are assigned, two to each group. PostgreSQL stores roles at the server level; these roles already existed when work began, so they were not recreated. The Part 5 script reapplied group membership, and validation confirmed four memberships with INHERIT TRUE and SET TRUE. The educational login roles have NULL passwords and are not intended for production access.',
173:'A preliminary pg_roles query confirmed that the two group roles and four user roles already existed.',
175:'Figure. Validation of existing PostgreSQL roles',
176:'The repeatable script assigned users to groups and returned four membership rows.',
178:'Figure. Group role members, INHERIT TRUE, and SET TRUE',
179:'Part 6. Privileges',
180:'Both groups received USAGE on the kolesa schema and SELECT on all 13 tables. Catalog editors can also INSERT, UPDATE, and DELETE rows in vehicles, listings, and listing_photos. Support operators have these privileges for inquiries and sales. PUBLIC access to the schema was revoked. The privilege catalog query returned 41 rows.',
181:'The query displayed the actual table-level GRANT privileges for each group.',
183:'Figure. Privileges of both groups on tables in the kolesa schema',
184:'SET ROLE tested permitted operations inside transactions followed by ROLLBACK, as well as two prohibited operations. The editor could not update inquiries; the support operator could not update vehicles. The script completed successfully and displayed both expected denials.',
186:'Figure. Expected denials during SET ROLE checks',
187:'The final check of all four roles confirmed that every user can read listings, only catalog editors can edit the catalog, and only support operators can edit inquiries.',
189:'Figure. Final effective privilege matrix for groups and users',
194:'CONCLUSION',
196:'The persistent PostgreSQL 18 database contains a linked Kolesa.kz schema with 13 tables and 18 listings. The schema and data were validated; two CSV and two JSON exports were created; 15 window queries were completed; group roles were configured; and the access matrix was verified. The report includes all SQL and authentic pgAdmin screenshots. Future work could add listing search and filters, change auditing, backups, and user authentication with individual passwords.',
222:'REFERENCES',
223:'1. Course materials: Project Parts 0–6 and Lectures 1–6 for Advanced Database Theory.',
224:'2. Kolesa.kz. Car listings. https://kolesa.kz/cars/ (accessed December 6, 2026).',
225:'3. PostgreSQL 18. COPY. https://www.postgresql.org/docs/18/sql-copy.html.',
226:'4. PostgreSQL 18. Window Functions. https://www.postgresql.org/docs/18/functions-window.html.',
227:'5. PostgreSQL 18. Database Roles. https://www.postgresql.org/docs/18/user-manag.html.',
228:'6. PostgreSQL 18. SET ROLE. https://www.postgresql.org/docs/18/sql-set-role.html.',
230:'APPENDIX. COMPLETE SQL SCRIPTS',
}

for idx, text in translations.items():
    p = doc.paragraphs[idx]
    # Preserve the template paragraph layout and base run formatting while replacing the language.
    old_run = p.runs[0] if p.runs else None
    size = old_run.font.size if old_run else None
    bold = old_run.bold if old_run else None
    align = p.alignment
    p.clear()
    query_label = re.match(r'^(Query \d+\.)\s*(.*)$', text)
    if query_label:
        r = p.add_run(query_label.group(1) + ' ')
        r.bold = True
        p.add_run(query_label.group(2))
    else:
        r = p.add_run(text)
        if bold is not None:
            r.bold = bold
    for run in p.runs:
        run.font.name = 'Times New Roman'
        run.font.color.rgb = RGBColor(0, 0, 0)
        if size:
            run.font.size = size
        run._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    p.alignment = align

props = doc.core_properties
props.title = 'Kolesa.kz Database Project. Parts 0–6'
props.author = 'Shyngys Konusov; Armanzhan Nurmakhan'
props.last_modified_by = props.author
props.subject = 'PostgreSQL project for Advanced Database Theory'
props.comments = ''
doc.save(OUT)
print(OUT)
print('paragraphs', len(doc.paragraphs), 'images', len(doc.inline_shapes))

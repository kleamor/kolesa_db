from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(r'C:\Users\ching\Documents\ExtendedDateBase\Kolesa_Project')
TEMPLATE=Path(r'C:\Users\ching\Documents\ExtendedDateBase\Project. Report Template (1).docx')
OUT=ROOT/'report'/'Kolesa_Project_Parts_0_6_RU_Final.docx'
EVIDENCE=ROOT/'evidence'
SQL=ROOT/'sql'

doc=Document(TEMPLATE)
ORIGINAL_PARAGRAPHS=list(doc.paragraphs)
ORIGINAL_TEXTS=[p.text.strip() for p in ORIGINAL_PARAGRAPHS]
BLACK=RGBColor(0,0,0)
FONT='Times New Roman'

def setp(p,text,size=12,bold=False,align=None):
    p.clear()
    r=p.add_run(text)
    r.font.name=FONT; r.font.size=Pt(size); r.font.color.rgb=BLACK; r.font.bold=bold
    r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),FONT)
    if align is not None: p.alignment=align
    return p

def add_after(anchor,text,size=12,bold_prefix=None,align=None,keep_with_next=False):
    p=doc.add_paragraph(style='Normal')
    p.paragraph_format.space_after=Pt(5)
    p.paragraph_format.line_spacing=1.05
    if align is not None: p.alignment=align
    if bold_prefix and text.startswith(bold_prefix):
        r=p.add_run(bold_prefix); r.bold=True
        r2=p.add_run(text[len(bold_prefix):])
        runs=(r,r2)
    else:
        runs=(p.add_run(text),)
    for r in runs:
        r.font.name=FONT; r.font.size=Pt(size); r.font.color.rgb=BLACK
        r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),FONT)
    p.paragraph_format.keep_with_next=keep_with_next
    anchor._p.addnext(p._p)
    return p

def add_image_after(anchor,filename,caption):
    f=EVIDENCE/filename
    if not f.exists(): raise FileNotFoundError(f)
    p=doc.add_paragraph(style='Normal')
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(2); p.paragraph_format.space_after=Pt(1)
    p.paragraph_format.keep_with_next=True
    run=p.add_run(); run.add_picture(str(f),width=Inches(6.05))
    anchor._p.addnext(p._p)
    c=doc.add_paragraph(style='Normal')
    c.alignment=WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_after=Pt(7)
    rr=c.add_run(caption); rr.font.name=FONT; rr.font.size=Pt(9); rr.font.color.rgb=BLACK
    rr._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),FONT)
    p._p.addnext(c._p)
    return c

def find(text, occurrence=-1):
    matches=[p for p,original_text in zip(ORIGINAL_PARAGRAPHS,ORIGINAL_TEXTS) if original_text==text]
    if not matches: raise KeyError(text)
    return matches[occurrence]

def remove_paragraph(p):
    p._p.getparent().remove(p._p)

# Cover: keep the supplied template's positions and remove its blank placeholders.
setp(find('Faculty of Digital Technologies, Creative Industries and Business'),'Факультет цифровых технологий, креативных индустрий и бизнеса',12,align=WD_ALIGN_PARAGRAPH.CENTER)
setp(find('Department of Computer Engineering'),'Кафедра компьютерной инженерии',12,align=WD_ALIGN_PARAGRAPH.CENTER)
setp(find('Project'),'ПРОЕКТ',36,align=WD_ALIGN_PARAGRAPH.CENTER)
setp(find('Course: Advanced Database Theory'),'Курс: Теория баз данных',14,align=WD_ALIGN_PARAGRAPH.CENTER)
setp(find('Topic: _______________'),'Тема: База данных автомобильных объявлений Kolesa.kz',14,align=WD_ALIGN_PARAGRAPH.CENTER)
setp(find('Done by student\t________________'),'Выполнили студенты:',14,align=WD_ALIGN_PARAGRAPH.RIGHT)
setp(find('______________________________',0),'Конусов Шыңғыс',14,align=WD_ALIGN_PARAGRAPH.RIGHT)
setp(find('______________________________',1),'Нурмахан Арманжан',14,align=WD_ALIGN_PARAGRAPH.RIGHT)
setp(find('Group\t\t_______________'),'Группа: не указана',14,align=WD_ALIGN_PARAGRAPH.RIGHT)
setp(find('Almaty 2026'),'Алматы, 2026',14,align=WD_ALIGN_PARAGRAPH.CENTER)

# Translate contents labels, remove sections outside the requested Parts 0–6.
for old,new in {
 'CONTENTS':'СОДЕРЖАНИЕ','INTRODUCTION':'ВВЕДЕНИЕ','DATABASE IMPLEMENTATION':'РЕАЛИЗАЦИЯ БАЗЫ ДАННЫХ',
 'Database Implementation':'Часть 0. Проектирование базы данных','PostgreSQL with CSV format ':'Часть 1. Выгрузка CSV',
 'PostgreSQL with JSON format':'Часть 2. Выгрузка JSON','Window functions':'Часть 3. Оконные функции',
 'Window functions (continuation)':'Часть 4. Оконные рамки и функции соседних строк','Roles':'Часть 5. Роли',
 'Privileges':'Часть 6. Права доступа','CONCLUSION':'ЗАКЛЮЧЕНИЕ','REFERENCES':'ИСТОЧНИКИ'
}.items():
    for p in list(doc.paragraphs):
        if p.text.strip()==old: setp(p,new,12)
for p in list(doc.paragraphs):
    if p.text.strip() in {'Transactions','Indexes','System Catalogs and Information Functions','Database Activity Monitoring','Backup and Recovery'} or p.text.strip().startswith('Copy here the Project. Part 7') or p.text.strip().startswith('Copy here the Project. Part 8') or p.text.strip().startswith('Copy here the Project. Part 9') or p.text.strip().startswith('Copy here the Project. Part 10') or p.text.strip().startswith('Copy here the Project. Part 11'):
        remove_paragraph(p)

# Body headings and introduction.
setp(find('INTRODUCTION'),'ВВЕДЕНИЕ',12,bold=True)
intro=find('Provide a background overview of your project’s topic, explaining its relevance, context, and the underlying problem or motivation that led to the development of the project.')
setp(intro,'Kolesa.kz — крупная площадка автомобильных объявлений, где покупатели ищут транспорт по марке, модели, городу, году выпуска, цене и техническим характеристикам. Для такой площадки важно хранить объявления без повторения справочных данных, связывать автомобили с продавцами, учитывать вопросы покупателей и фиксировать завершённые сделки. В проекте создана реляционная база PostgreSQL для учебной модели такого сервиса. Все пользователи, автомобили, цены, вопросы и продажи в базе вымышлены.',12)
setp(find('DATABASE IMPLEMENTATION'),'РЕАЛИЗАЦИЯ БАЗЫ ДАННЫХ',12,bold=True)
setp(find('Database Implementation'),'Часть 0. Предметная область и структура базы',12,bold=True)
setp(find('PostgreSQL with CSV format'),'Часть 1. Выгрузка CSV',12,bold=True)
setp(find('PostgreSQL with JSON format'),'Часть 2. Выгрузка JSON',12,bold=True)
setp(find('Window functions'),'Часть 3. Оконные функции',12,bold=True)
setp(find('Window functions (continuation)'),'Часть 4. Оконные рамки и функции соседних строк',12,bold=True)
setp(find('Roles'),'Часть 5. Роли',12,bold=True)
setp(find('Privileges'),'Часть 6. Права доступа',12,bold=True)

# Part 0 design, normalization, row counts, diagram, and live validation screenshot.
p0=find('Copy here the Part 0')
setp(p0,'База kolesa_project_v2 работает в постоянном локальном экземпляре PostgreSQL 18. Схема kolesa содержит 13 связанных таблиц: cities (6 строк), brands (5), models (12), body_types (4), fuel_types (4), transmissions (3), app_users (8), vehicles (18), listings (18), listing_photos (18), favorites (12), inquiries (12) и sales (6). В каждой таблице есть первичный ключ, а внешние ключи связывают объявления с автомобилями, городами и пользователями.',12)
a=add_after(p0,'Структура приведена к третьей нормальной форме. Справочные значения марки, модели, кузова, топлива, коробки передач и города вынесены отдельно. Спецификации зависят от vehicle_id, поля объявления — от listing_id, а избранное, фотографии, обращения и продажи хранятся как отдельные отношения. Это сокращает дублирование и позволяет проверять связи ограничениями внешних ключей.',12)
a=add_image_after(a,'p0_er_diagram.png','Рисунок. ER-диаграмма базы Kolesa.kz')
a=add_after(a,'Запрос к системному каталогу подсчитал строки во всех 13 таблицах. На скриншоте видны запрос и первые строки результата; строка состояния pgAdmin подтверждает, что найдено 13 таблиц.',12,keep_with_next=True)
a=add_image_after(a,'p0_validation_query_v2.png','Рисунок. Проверка таблиц и количества записей в pgAdmin 4')

# Part 1 and Part 2 export results. Each screenshot contains the executed SQL and COPY result.
p1=find('Copy here the Project. Part 1')
setp(p1,'Для команды из двух студентов подготовлены две CSV-выгрузки. Первая выбирает активные объявления в Алматы и Астане стоимостью от 6 до 15 млн тенге и сортирует их по цене. Сервер вернул COPY 8; файл содержит восемь строк данных. Вторая группирует объявления по марке, считает количество и цену и оставляет группы не менее чем с двумя объявлениями. Сервер вернул COPY 5. Файлы сохранены в папке exports проекта.',12)
a=add_after(p1,'Экспорт 1. Активные объявления двух городов в заданном диапазоне цены. Результат сервера: COPY 8.',12,keep_with_next=True)
a=add_image_after(a,'p1_csv_export1_pgadmin.png','Рисунок. CSV-экспорт активных объявлений, результат COPY 8')
a=add_after(a,'Экспорт 2. Сводка по маркам с COUNT, AVG, MIN, MAX и HAVING. Результат сервера: COPY 5.',12,keep_with_next=True)
a=add_image_after(a,'p1_csv_export2_pgadmin.png','Рисунок. Сводный CSV-экспорт по маркам, результат COPY 5')

p2=find('Copy here the Project. Part 2')
setp(p2,'Для JSON сформированы два упорядоченных массива. Первый включает шесть активных объявлений марок Toyota и Hyundai с городом, годом, пробегом и ценой. Второй содержит шесть завершённых продаж с датой, маркой, моделью, городом, ценой объявления и продажи. PostgreSQL подтвердил каждую выгрузку результатом COPY 1. JSON-файлы сохранены в exports и содержат только поля, необходимые для анализа.',12)
a=add_after(p2,'Экспорт 1. Активные объявления Toyota и Hyundai преобразованы в JSON-массив. Результат COPY 1.',12,keep_with_next=True)
a=add_image_after(a,'p2_json_export1_pgadmin.png','Рисунок. JSON-экспорт активных Toyota и Hyundai, результат COPY 1')
a=add_after(a,'Экспорт 2. Завершённые сделки отсортированы по дате продажи и преобразованы в JSON-массив. Результат COPY 1.',12,keep_with_next=True)
a=add_image_after(a,'p2_json_export2_pgadmin.png','Рисунок. JSON-экспорт завершённых продаж, результат COPY 1')

# Parts 3 and 4: explain each query and place its actual pgAdmin output immediately after.
p3=find('Copy here the Project. Part 3')
setp(p3,'В части выполнено семь запросов с оконными функциями. Они возвращают исходные объявления, добавляя к каждой строке среднее, накопительный итог, ранг, номер или ценовую группу. Каждый запрос отдельно запускался в pgAdmin 4; на снимке виден его SQL и табличный результат.',12)
q3=[
('Запрос 1. Средняя цена всех объявлений.','AVG(asking_price_kzt) OVER () повторяет общее среднее значение для каждой строки; результат — 18 объявлений.'),
('Запрос 2. Средняя цена по городам.','PARTITION BY city_id рассчитывает собственное среднее для города и сохраняет каждое объявление.'),
('Запрос 3. Накопительная сумма по марке.','SUM с PARTITION BY brand_id и сортировкой по дате показывает накопленную стоимость объявлений марки.'),
('Запрос 4. Ранг цены внутри марки.','RANK присваивает позиции по цене; при совпадении значений следующий ранг может пропускаться.'),
('Запрос 5. Плотный ранг цены внутри города.','DENSE_RANK ранжирует объявления по цене без пропусков после одинаковых цен.'),
('Запрос 6. Номер объявления по свежести в городе.','ROW_NUMBER нумерует объявления по убыванию даты публикации и уникальному listing_id.'),
('Запрос 7. Четыре ценовые группы.','NTILE(4) распределяет 18 объявлений по четырём почти равным группам в порядке цены.'),
]
a=p3
for i,(label,desc) in enumerate(q3,1):
    a=add_after(a,label+' '+desc,12,bold_prefix=label,keep_with_next=True)
    a=add_image_after(a,('p3_q01_pgadmin_output.png' if i==1 else f'p3_q{i:02d}_pgadmin.png'),f'Рисунок. Часть 3, запрос {i}: SQL и результат pgAdmin 4')

p4=find('Copy here the Project. Part 4')
setp(p4,'В части 4 проверены восемь способов задавать оконную рамку и читать соседние значения. ROWS отсчитывает физические строки, RANGE — диапазон значения цены. LAG и LEAD берут предыдущую и следующую цену; VALUE-функции находят минимальное, максимальное и второе значение в полном окне.',12)
q4=[
('Запрос 1. Накопительное число объявлений в городе.','Явная рамка ROWS от начала окна до текущей строки увеличивает счётчик при каждой записи.'),
('Запрос 2. Скользящее среднее по трём строкам.','ROWS BETWEEN 2 PRECEDING AND CURRENT ROW усредняет текущую цену и до двух предыдущих объявлений марки.'),
('Запрос 3. Количество близких цен.','RANGE считает объявления с ценой в пределах одного миллиона тенге ниже текущей цены.'),
('Запрос 4. Предыдущая цена марки.','LAG возвращает цену предыдущего объявления марки по времени публикации; для первой строки значение NULL.'),
('Запрос 5. Следующая цена города.','LEAD возвращает цену следующего объявления в городе по времени публикации; для последнего значения нет.'),
('Запрос 6. Минимальная цена марки.','FIRST_VALUE с полной рамкой повторяет минимальную цену марки для каждого объявления.'),
('Запрос 7. Максимальная цена марки.','LAST_VALUE с UNBOUNDED FOLLOWING находит максимум по полной группе, а не только до текущей строки.'),
('Запрос 8. Вторая минимальная цена города.','NTH_VALUE с полным окном возвращает вторую цену по возрастанию; результат содержит 18 объявлений.'),
]
a=p4
for i,(label,desc) in enumerate(q4,1):
    a=add_after(a,label+' '+desc,12,bold_prefix=label,keep_with_next=True)
    a=add_image_after(a,f'p4_q{i:02d}_pgadmin.png',f'Рисунок. Часть 4, запрос {i}: SQL и результат pgAdmin 4')

# Roles and privilege evidence.
p5=find('Copy here the Project. Part 5')
setp(p5,'В проекте используются две групповые роли: kolesa_catalog_editor (NOLOGIN, INHERIT) и kolesa_support_operator (NOLOGIN, NOINHERIT). Четыре роли пользователей распределены по две в каждой группе. PostgreSQL хранит роли на уровне всего сервера; при начале работы они уже существовали, поэтому повторное создание пропущено. Скрипт Part 5 повторно назначил членство, а проверка подтвердила четыре связи с INHERIT TRUE и SET TRUE. Учебные login-роли имеют NULL-пароль и не предназначены для рабочего входа.',12)
a=add_after(p5,'Предварительный запрос pg_roles подтвердил наличие двух групповых и четырёх пользовательских ролей.',12,keep_with_next=True)
a=add_image_after(a,'p5_existing_roles_v2.png','Рисунок. Проверка существующих ролей PostgreSQL')
a=add_after(a,'Повторяемый скрипт назначил пользователей группам и вернул четыре строки членства.',12,keep_with_next=True)
a=add_image_after(a,'p5_roles_output_v2.png','Рисунок. Участники групповых ролей, INHERIT TRUE и SET TRUE')

p6=find('Copy here the Project. Part 6')
setp(p6,'Обе группы получили USAGE на схему kolesa и SELECT на 13 таблиц. Редакторы каталога дополнительно могут INSERT, UPDATE и DELETE для vehicles, listings и listing_photos. Операторы поддержки имеют такие права для inquiries и sales. Права PUBLIC на схему отозваны. Запрос каталога привилегий вернул 41 строку.',12)
a=add_after(p6,'Запрос вывел фактические GRANT-привилегии по таблицам для каждой группы.',12,keep_with_next=True)
a=add_image_after(a,'p6_privileges_output_v2.png','Рисунок. Привилегии двух групп на таблицы схемы kolesa')
a=add_after(a,'SET ROLE проверил разрешённые операции внутри транзакций с последующим ROLLBACK, а также две запрещённые операции. Редактор не смог обновить inquiries; оператор поддержки не смог обновить vehicles. Скрипт завершился успешно и вывел оба ожидаемых отказа.',12,keep_with_next=True)
a=add_image_after(a,'p6_role_checks_output_v2.png','Рисунок. Ожидаемые запреты при проверке SET ROLE')
a=add_after(a,'Итоговая проверка четырёх ролей подтвердила чтение объявлений всеми участниками, право редактирования каталога только у редакторов и право редактирования обращений только у поддержки.',12,keep_with_next=True)
a=add_image_after(a,'p6_privilege_summary_output_v2.png','Рисунок. Итоговая матрица эффективных прав групп и участников')

# Conclusion, remove the template's GitHub instruction, and list actual sources.
setp(find('CONCLUSION'),'ЗАКЛЮЧЕНИЕ',12,bold=True)
con=find('Provide a conclusion that summarizes the key outcomes of the project, reflects on the achieved results, and outlines the main contributions and possible directions for further improvement or development.')
setp(con,'В постоянной базе PostgreSQL 18 создана связанная схема Kolesa.kz из 13 таблиц и 18 объявлений. Проверены структура и заполнение, созданы два CSV и два JSON-экспорта, выполнены 15 оконных запросов, настроены групповые роли и подтверждена матрица доступа. Все SQL и фактические снимки работы pgAdmin включены в отчёт. В дальнейшем проект можно расширить поиском и фильтрами объявлений, аудитом изменений, резервным копированием и аутентификацией пользователей с индивидуальными паролями.',12)
for p in list(doc.paragraphs):
    if p.text.startswith('! Upload your project to GitHub'): remove_paragraph(p)
setp(find('REFERENCES'),'ИСТОЧНИКИ',12,bold=True)
ref=find('List here the sources of information used for the project, such as books, online resources, and lecture materials.')
setp(ref,'1. Материалы курса: Project Parts 0–6 и лекции 1–6 по Advanced Database Theory.',12)
a=add_after(ref,'2. Kolesa.kz. Раздел автомобильных объявлений. https://kolesa.kz/cars/ (дата обращения: 6 декабря 2026 года).',12)
a=add_after(a,'3. PostgreSQL 18. COPY. https://www.postgresql.org/docs/18/sql-copy.html.',12)
a=add_after(a,'4. PostgreSQL 18. Window Functions. https://www.postgresql.org/docs/18/functions-window.html.',12)
a=add_after(a,'5. PostgreSQL 18. Database Roles. https://www.postgresql.org/docs/18/user-manag.html.',12)
a=add_after(a,'6. PostgreSQL 18. SET ROLE. https://www.postgresql.org/docs/18/sql-set-role.html.',12)

# Appendix with the exact executable SQL used for Parts 0–6 and the final access summary.
app=doc.add_paragraph(style='Normal')
r=app.add_run('ПРИЛОЖЕНИЕ. ПОЛНЫЕ SQL-СКРИПТЫ'); r.font.name=FONT; r.font.size=Pt(16); r.font.bold=True; r.font.color.rgb=BLACK
r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),FONT)
scripts=['00_schema_seed.sql','01_exports_v2.sql','02_window_part3.sql','03_window_part4.sql','04_roles_v2.sql','05_privileges.sql','06_role_checks.sql','06_privilege_summary_v2.sql']
for name in scripts:
    h=doc.add_paragraph(style='Normal')
    h.paragraph_format.page_break_before=True
    rr=h.add_run(name); rr.font.name=FONT; rr.font.size=Pt(13); rr.font.bold=True; rr.font.color.rgb=BLACK
    rr._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),FONT)
    for line in (SQL/name).read_text(encoding='utf-8').splitlines():
        p=doc.add_paragraph(style='Normal')
        p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.0
        r=p.add_run(line or ' '); r.font.name='Consolas'; r.font.size=Pt(7.5); r.font.color.rgb=BLACK
        r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'Consolas')
# Preserve the template's one-section page system and ensure all visible footers remain empty.
for section in doc.sections:
    for fp in section.footer.paragraphs: fp.clear()
props=doc.core_properties
props.title='Проект базы данных Kolesa.kz. Части 0–6'
props.author='Конусов Шыңғыс; Нурмахан Арманжан'
props.last_modified_by='Конусов Шыңғыс; Нурмахан Арманжан'
props.comments=''
props.subject='Проект PostgreSQL для курса Advanced Database Theory'
doc.save(OUT)
print(OUT)
print('paragraphs',len(doc.paragraphs),'images',len(doc.inline_shapes),'sections',len(doc.sections))


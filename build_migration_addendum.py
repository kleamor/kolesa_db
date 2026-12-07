from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "report" / "Kolesa_Main_Server_Migration.docx"
EVIDENCE = ROOT / "evidence"


def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def borders(cell):
    tc_pr = cell._tc.get_or_add_tcPr()
    bd = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        line = OxmlElement(f"w:{edge}")
        line.set(qn("w:val"), "single")
        line.set(qn("w:sz"), "4")
        line.set(qn("w:color"), "D9D9D9")
        bd.append(line)
    tc_pr.append(bd)


def add_image(doc, filename, caption, width=5.4):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(EVIDENCE / filename), width=Inches(width))
    cap = doc.add_paragraph(caption, style="Caption")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.keep_together = True
    cap.paragraph_format.keep_with_next = False
    cap.paragraph_format.space_after = Pt(10)


doc = Document()
section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
section.top_margin = Inches(0.72)
section.bottom_margin = Inches(0.72)
section.left_margin = Inches(0.8)
section.right_margin = Inches(0.8)

normal = doc.styles["Normal"]
normal.font.name = "Aptos"
normal.font.size = Pt(10.5)
normal.font.color.rgb = RGBColor(0, 0, 0)
normal.paragraph_format.space_after = Pt(7)

for name, size, before, after in (("Title", 18, 0, 10), ("Heading 1", 13, 14, 6), ("Heading 2", 11, 10, 4)):
    style = doc.styles[name]
    style.font.name = "Aptos"
    style.font.size = Pt(size)
    style.font.bold = True
    style.font.color.rgb = RGBColor(0, 0, 0)
    style.paragraph_format.space_before = Pt(before)
    style.paragraph_format.space_after = Pt(after)

title_ppr = doc.styles["Title"]._element.get_or_add_pPr()
for node in list(title_ppr):
    if node.tag == qn("w:pBdr"):
        title_ppr.remove(node)

caption = doc.styles["Caption"]
caption.font.name = "Aptos"
caption.font.size = Pt(9)
caption.font.color.rgb = RGBColor(50, 50, 50)

doc.add_paragraph("Перенос базы данных Kolesa на основной сервер", style="Title")
doc.add_paragraph("Конусов Шыңғыс и Нурмахан Арманжан  |  21 октября 2026 года")
doc.add_paragraph(
    "База учебного проекта Kolesa.kz перенесена с временного локального экземпляра PostgreSQL "
    "в установленную службу PostgreSQL 18. Все 13 таблиц сохранили количество записей, "
    "а шесть проектных ролей получили ожидаемые права. Основная база доступна на порту 5432; "
    "временный экземпляр остановлен, резервная копия сохранена."
)

doc.add_paragraph("Этапы переноса", style="Heading 1")
steps = [
    "До переноса создана резервная копия исходной базы в формате pg_dump custom: backups/kolesa_project_source.dump.",
    "В службе postgresql-x64-18 создана отдельная база kolesa_project. Существующие базы careerpath_db и postgres не изменялись.",
    "В новой базе выполнен sql/00_schema_seed.sql: создана схема kolesa, 13 таблиц и учебные записи.",
    "Выполнены sql/04_roles.sql и sql/05_privileges.sql: созданы две групповые и четыре пользовательские роли, назначены права на таблицы.",
    "Выполнен исправленный sql/06_role_checks.sql, затем read-only проверка sql/07_server_validation.sql. Источник и приёмник сопоставлены по всем 13 таблицам.",
]
for item in steps:
    doc.add_paragraph(item, style="List Number")

doc.add_paragraph("Подключение к основной службе", style="Heading 1")
p = doc.add_paragraph()
p.add_run("Проверочный запрос: ").bold = True
p.add_run("SELECT current_database(), inet_server_port(), current_user;")
doc.add_paragraph("Результат: kolesa_project, 5432, postgres. Служба Windows работает с типом запуска Automatic.")
add_image(doc, "migration_server_identity.png", "Рисунок 1. Идентификатор базы и порт основного сервера в pgAdmin")

doc.add_paragraph("Сверка данных", style="Heading 1")
doc.add_paragraph(
    "Для каждой таблицы выполнен SELECT count(*) из sql/07_server_validation.sql. "
    "Результат на основном сервере совпал с временным экземпляром:"
)
counts = [
    ("app_users", 8), ("body_types", 4), ("brands", 5), ("cities", 6),
    ("favorites", 12), ("fuel_types", 4), ("inquiries", 12),
    ("listing_photos", 18), ("listings", 18), ("models", 12),
    ("sales", 6), ("transmissions", 3), ("vehicles", 18),
]
table = doc.add_table(rows=1, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
table.columns[0].width = Inches(3.7)
table.columns[1].width = Inches(1.2)
for i, heading in enumerate(("Таблица", "Строк")):
    cell = table.rows[0].cells[i]
    cell.text = heading
    shade(cell, "DCE8F3")
    borders(cell)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    for run in cell.paragraphs[0].runs:
        run.bold = True
for name, count in counts:
    cells = table.add_row().cells
    cells[0].text = name
    cells[1].text = str(count)
    cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for cell in cells:
        borders(cell)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for paragraph in cell.paragraphs:
            paragraph.paragraph_format.space_after = Pt(0)
            for run in paragraph.runs:
                run.font.size = Pt(9)

add_image(doc, "migration_counts_top.png", "Рисунок 2. Первые строки результата подсчёта")
add_image(doc, "migration_counts_bottom.png", "Рисунок 3. Последние строки результата подсчёта")

doc.add_paragraph("Проверка прав доступа", style="Heading 1")
doc.add_paragraph(
    "Запрос sql/07_server_validation.sql проверил SELECT и UPDATE для каждой из шести ролей. "
    "Редакторы могут изменять listings, но не inquiries или sales. Операторы поддержки "
    "могут изменять inquiries и sales, но не listings."
)
add_image(doc, "migration_role_matrix.png", "Рисунок 4. Права групповых и пользовательских ролей", width=4.8)
doc.add_paragraph(
    "Тест sql/06_role_checks.sql проверил разрешённые действия в транзакциях с ROLLBACK и "
    "ожидаемые отказы. Повторный SET ROLE после ROLLBACK учитывает выполнение скрипта "
    "единым пакетом в pgAdmin. Обе запрещённые операции завершились ожидаемым отказом; "
    "скрипт выполнился успешно."
)
add_image(doc, "migration_role_checks.png", "Рисунок 5. Два ожидаемых отказа без изменения данных")

doc.add_paragraph("Запуск и сохранность", style="Heading 1")
doc.add_paragraph(
    "Для работы откройте pgAdmin 4 и выберите Servers > PostgreSQL 18 > Databases > "
    "kolesa_project. Параметры подключения: 127.0.0.1:5432, база kolesa_project, "
    "пользователь postgres. Пароль основного сервера не записан в проект. "
    "Демонстрационные LOGIN-роли имеют NULL-пароли и не предназначены для прямого входа."
)
doc.add_paragraph(
    "Временный экземпляр на порту 55432 остановлен. Его каталог runtime/pgdata и файл "
    "backups/kolesa_project_source.dump оставлены как аварийный источник восстановления. "
    "Повторно запускать sql/00_schema_seed.sql на действующей базе нельзя: он удаляет "
    "и создаёт заново схему kolesa."
)

OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print(OUT)

"""只读提取官方 AI 章程与论文模板中的声明要求，用于提交前核验。"""
from pathlib import Path

from docx import Document
from pypdf import PdfReader


ROOT = Path("E:/华数杯/2026年第七届华数杯数学建模竞赛赛题")
charter = next(ROOT.glob("*人工智能工具使用章程.pdf"))
template = ROOT / "2026第七届华数杯竞赛论文模板.docx"

reader = PdfReader(charter)
print(f"CHARTER={charter.name}\nPAGES={len(reader.pages)}")
for index, page in enumerate(reader.pages, start=1):
    print(f"\n--- CHARTER PAGE {index} ---\n{page.extract_text()}")

doc = Document(template)
print("\n--- TEMPLATE PARAGRAPHS ---")
for para in doc.paragraphs:
    if para.text.strip():
        print(para.text)
print("\n--- TEMPLATE TABLES ---")
for table in doc.tables:
    for row in table.rows:
        print(" | ".join(cell.text.replace("\n", " / ") for cell in row.cells))

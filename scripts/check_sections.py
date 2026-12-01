"""Compare planned section titles with native DOCX headings and extracted PDF lines."""

import argparse
import sys
from pathlib import Path

from docx import Document
from pypdf import PdfReader


def standard_titles(language):
    guide = Path(__file__).resolve().parents[1] / "references" / "writing-guide.md"
    column = {"zh": 0, "en": 1}[language]
    titles = set()
    for line in guide.read_text(encoding="utf-8").splitlines():
        if line.startswith("| ") and not line.startswith("| 中文标题 |"):
            cells = line.strip("|").split("|")
            titles.add(cells[column].strip())
    return titles


def check(args):
    planned = args.sections
    if not planned or len(set(planned)) != len(planned):
        raise ValueError("栏目清单不能为空或包含重复项")
    allowed = set(planned) if args.lang == "other" else standard_titles(args.lang)
    unknown = set(planned) - allowed
    if unknown:
        raise ValueError("未使用规范栏目名：" + "、".join(sorted(unknown)))

    document = Document(args.docx)
    headings = [p.text for p in document.paragraphs if p.style.style_id == "Heading1"]
    if headings != planned:
        raise ValueError(f"DOCX 一级标题与预期不一致：{headings!r}")

    pages = PdfReader(args.pdf).pages
    if len(pages) != 1:
        raise ValueError(f"PDF 页数为 {len(pages)}，应为 1")
    # Only strip line-edge whitespace. Internal spacing can split a heading for a parser.
    lines = [line.strip() for line in (pages[0].extract_text() or "").splitlines()]
    pdf_sections = [line for line in lines if line in allowed]
    if pdf_sections != planned:
        raise ValueError(f"PDF 独立标题行与预期不一致：{pdf_sections!r}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--lang", choices=("zh", "en", "other"), required=True,
                        help="同页多语言版本填标题的主语言；其他语言按已确定的标题核对")
    parser.add_argument("--sections", nargs="+", required=True,
                        help='按顺序传入预期栏目；含空格的标题用引号包住')
    args = parser.parse_args()
    try:
        check(args)
    except ValueError as error:
        sys.exit(str(error))
    print("DOCX 一级标题和单页 PDF 提取的栏目行与预期一致。")

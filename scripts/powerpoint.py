# /// script
# requires-python = ">=3.10"
# dependencies = ["python-pptx==1.0.2"]
# ///
"""Export the Beamer PDF as full-slide images with one notes section per page."""

import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from pptx import Presentation
from pptx.util import Inches

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "build/main.pdf"
NOTES = ROOT / "notes/DrugCoding-汇报讲稿.md"


def export(pdf: Path, notes: Path, output: Path) -> None:
    sections = notes.read_text(encoding="utf-8").strip().split("\n---\n")
    deck = Presentation()
    deck.slide_width, deck.slide_height = Inches(40 / 3), Inches(7.5)
    blank = deck.slide_layouts[6]

    with TemporaryDirectory() as tmp:
        prefix = Path(tmp) / "page"
        subprocess.run(
            ["pdftoppm", "-png", "-scale-to", "3840", pdf, prefix], check=True
        )
        pages = sorted(prefix.parent.glob("page-*.png"),
                       key=lambda path: int(path.stem.split("-")[-1]))
        if len(pages) != len(sections) or not all(s.strip() for s in sections):
            raise ValueError(f"PDF 共 {len(pages)} 页，讲稿须有同样数量的非空段落")
        for page, section in zip(pages, sections, strict=True):
            slide = deck.slides.add_slide(blank)
            slide.shapes.add_picture(str(page), 0, 0, deck.slide_width, deck.slide_height)
            slide.notes_slide.notes_text_frame.text = section.strip()

    deck.save(str(output))


if __name__ == "__main__":
    if not PDF.is_file():
        raise SystemExit("请先用 latexmk 生成 build/main.pdf")
    export(PDF, NOTES, PDF.with_name("DrugCoding-汇报.pptx"))

from pathlib import Path

import fitz


SOURCE = Path(r"C:\Users\ycy78\Desktop\CCM2603412.pdf")
OUT = Path(__file__).with_name("ccm2603412_page_previews")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    pdf = fitz.open(SOURCE)
    # Cover/early body, identified defects, declaration/references, appendix start/end.
    pages = [0, 3, 49, 50, 51, 52, 54, 55, len(pdf) - 1]
    for pno in pages:
        pix = pdf[pno].get_pixmap(matrix=fitz.Matrix(1.6, 1.6), alpha=False)
        pix.save(OUT / f"page-{pno + 1:03d}.png")
    print(f"pages={len(pdf)}; previews={len(pages)}; out={OUT}")


if __name__ == "__main__":
    main()

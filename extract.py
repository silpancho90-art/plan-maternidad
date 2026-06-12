import pdfplumber
import os
import glob

pdfs = sorted(glob.glob("*.pdf"))
for pdf_path in pdfs:
    print("=" * 100)
    print("FILE:", pdf_path)
    print("=" * 100)
    with pdfplumber.open(pdf_path) as pdf:
        print(f"Number of pages: {len(pdf.pages)}")
        for i, page in enumerate(pdf.pages):
            print(f"\n----- PAGE {i+1} (text) -----")
            text = page.extract_text() or ""
            print(text)
            tables = page.extract_tables()
            if tables:
                for t_idx, table in enumerate(tables):
                    print(f"\n----- PAGE {i+1} TABLE {t_idx+1} -----")
                    for row in table:
                        cells = ["" if c is None else c.replace("\n"," ") for c in row]
                        print(" | ".join(cells))
    print("\n\n")

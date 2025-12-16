import pdfplumber

def extract_tables(pdf_path):
    tables_data = []

    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            tables = page.extract_tables()
            for table in tables:
                cleaned_rows = []
                for row in table:
                    if row:
                        cleaned_row = [
                            cell if cell is not None else "" for cell in row
                        ]
                        cleaned_rows.append(" | ".join(cleaned_row))

                if cleaned_rows:
                    table_text = "\n".join(cleaned_rows)
                    tables_data.append({
                        "content": table_text,
                        "page": i + 1,
                        "type": "table"
                    })

    return tables_data

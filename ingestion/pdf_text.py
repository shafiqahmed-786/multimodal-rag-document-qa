import fitz  

def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    pages = []
    for i, page in enumerate(doc):
        text = page.get_text()
        if text.strip():
            pages.append({
                "content": text,
                "page": i + 1,
                "type": "text"
            })
    return pages

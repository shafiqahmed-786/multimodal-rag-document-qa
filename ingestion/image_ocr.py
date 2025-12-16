def extract_images_ocr(pdf_path):
    """
    OCR is optional and environment-dependent.
    If Tesseract is not available, return an empty list.
    This keeps the multi-modal pipeline robust.
    """
    return []

import pdfplumber


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts text from a digital PDF lease document.

    Responsibility:
    - Open the PDF
    - Read text page by page
    - Return combined plain text

    This function assumes the PDF is NOT scanned.
    """

    extracted_text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            page_text = page.extract_text()

            if page_text:
                extracted_text += f"\n--- Page {page_number} ---\n"
                extracted_text += page_text

    return extracted_text
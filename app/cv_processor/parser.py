import fitz
from docx import Document
from docx.oxml.ns import qn
import io


def extract_all_docx_text(file_bytes: bytes) -> str:
    doc = Document(io.BytesIO(file_bytes))
    text_parts = []

    # 1. Regular paragraphs
    for para in doc.paragraphs:
        if para.text.strip():
            text_parts.append(para.text.strip())

    # 2. Tables (many CVs use tables for layout)
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    if para.text.strip():
                        text_parts.append(para.text.strip())

    # 3. Headers and footers
    for section in doc.sections:
        for header_para in section.header.paragraphs:
            if header_para.text.strip():
                text_parts.append(header_para.text.strip())
        for footer_para in section.footer.paragraphs:
            if footer_para.text.strip():
                text_parts.append(footer_para.text.strip())

    # 4. Text boxes (stored in XML as txbxContent)
    for shape in doc.element.body.iter():
        if shape.tag.endswith("}txbxContent"):
            for child in shape.iter():
                if child.tag.endswith("}t") and child.text and child.text.strip():
                    text_parts.append(child.text.strip())

    # Remove duplicates while keeping order
    seen = set()
    unique_parts = []
    for part in text_parts:
        if part not in seen:
            seen.add(part)
            unique_parts.append(part)

    return "\n".join(unique_parts)


def parse_cv(file_bytes: bytes, filename: str) -> str:
    ext = filename.lower().split(".")[-1]

    if ext == "pdf":
        text = ""
        try:
            with fitz.open(stream=file_bytes, filetype="pdf") as pdf:
                for page in pdf:
                    text += page.get_text()
        except Exception as exc:
            raise ValueError(f"PDF read error: {str(exc)}") from exc

        # If text is empty or too short, PDF may be image-based.
        if len(text.strip()) < 50:
            text = ""
            try:
                with fitz.open(stream=file_bytes, filetype="pdf") as pdf:
                    for page in pdf:
                        blocks = page.get_text("blocks")
                        for block in blocks:
                            if len(block) > 4:
                                text += str(block[4]) + "\n"
            except Exception:
                pass

        if len(text.strip()) < 50:
            raise ValueError(
                "Could not extract text from this PDF. "
                "Your PDF appears to be scanned/image-based. "
                "Please use a PDF created from a Word document, "
                "or export your CV as PDF from Microsoft Word/Google Docs."
            )

        return text.strip()

    if ext in ["docx", "doc"]:
        try:
            text = extract_all_docx_text(file_bytes)
            if len(text.strip()) < 50:
                raise ValueError(
                    "Word document appears to be empty or uses unsupported formatting. "
                    "Please make sure your CV has actual typed text (not just images)."
                )
            return text.strip()
        except Exception as exc:
            raise ValueError(f"Word document read error: {str(exc)}") from exc

    raise ValueError(f"Unsupported file type: {ext}. Use PDF or DOCX only.")

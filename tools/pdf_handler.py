"""PDF Handling Tools"""
import fitz
from config.settings import logger

def extract_text_layer(file_bytes):
    """Extract text from PDF"""
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    text = ""
    try:
        for page in doc:
            text += page.get_text()
        logger.info(f"Extracted {len(text)} chars from text layer")
    except Exception as e:
        logger.warning(f"Text extraction failed: {str(e)}")
    return text, doc

def pdf_to_images(doc, dpi=200):
    """Convert PDF pages to images"""
    images = []
    for page in doc:
        pix = page.get_pixmap(dpi=dpi)
        images.append(pix.tobytes("png"))
    logger.info(f"Converted {len(images)} pages to images")
    return images

def get_pdf_info(file_bytes):
    """Get PDF metadata"""
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    return {
        "pages": len(doc),
        "size_kb": len(file_bytes) / 1024
    }

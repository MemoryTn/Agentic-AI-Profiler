"""Vision OCR Tool - Enhanced with detailed prompting"""
import ollama
from config.settings import logger

def vision_ocr(image_bytes, api_url, model):
    """Extract text from image using OCR with enhanced prompt"""
    try:
        client = ollama.Client(host=api_url)
        
        # Enhanced OCR prompt for thorough extraction
        response = client.chat(
            model=model,
            messages=[{
                "role": "user",
                "content": (
                    "You are an expert OCR system. Extract ALL text from this resume/document image.\n\n"
                    "CRITICAL INSTRUCTIONS:\n"
                    "1. Read EVERY word, number, symbol visible in the image\n"
                    "2. Extract contact information (name, email, phone, location)\n"
                    "3. Extract education details (university, GPA, major)\n"
                    "4. Extract ALL work experience, projects, and descriptions\n"
                    "5. Extract ALL skills (technical and soft skills)\n"
                    "6. Preserve BOTH Thai and English text exactly as written\n"
                    "7. Maintain original structure and formatting\n"
                    "8. Do NOT skip sections - even small details matter\n"
                    "9. Do NOT summarize - transcribe verbatim\n"
                    "10. Output ONLY the extracted text, no commentary\n\n"
                    "Be extremely thorough. A good resume extraction should be several paragraphs long."
                ),
                "images": [image_bytes]
            }]
        )
        
        text = response["message"]["content"]
        
        # Validation
        if len(text) < 100:
            logger.warning(f"⚠️ SUSPICIOUS: Only {len(text)} chars extracted")
            logger.warning(f"Preview: '{text[:200]}'")
        else:
            logger.info(f"✅ OCR Success: extracted {len(text)} chars")
            logger.info(f"Preview: '{text[:100]}...'")
        
        return text
        
    except Exception as e:
        logger.error(f"❌ OCR Exception: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        return f"[Error: {str(e)}]"

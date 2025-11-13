from pdfminer.high_level import extract_text
import re

def extract_and_normalize(file_path: str) -> str:
    """Extract text safely from PDF and normalize layout."""
    try:
        text = extract_text(file_path)
        if not text:
            return ""
        text = text.lower()
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'page\s*\d+\s*of\s*\d+', '', text)
        return text.strip()
    except Exception as e:
        print(f"[WARN] Could not read {file_path}: {e}")
        return ""

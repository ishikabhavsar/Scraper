import pdfplumber
import docx

def read_resume_text(file_path):
    """
    Reads text from a file. Currently supports .txt.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading resume: {e}"

def read_resume_from_file_object(file_obj):
    """
    Reads text from a file-like object (e.g. from Streamlit).
    Supports .txt, .pdf, .docx.
    """
    try:
        # Determine file type from the file object's name attribute if available
        filename = getattr(file_obj, "name", "").lower()
        
        if filename.endswith(".pdf"):
            with pdfplumber.open(file_obj) as pdf:
                text = ""
                for page in pdf.pages:
                    text += page.extract_text() + "\n"
                return text
        
        elif filename.endswith(".docx"):
            doc = docx.Document(file_obj)
            return "\n".join([para.text for para in doc.paragraphs])
            
        else:
            # Default to text (utf-8)
            return file_obj.read().decode("utf-8")
            
    except Exception as e:
        return f"Error reading resume file object: {e}"

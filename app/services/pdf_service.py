from pypdf import PdfReader
from pypdf.errors import PdfReadError
from io import BytesIO

def extract_pdf_text(file_path: str) -> str:
    text=""
    try: 
     reader = PdfReader(file_path)

     for page in reader.pages:
        text+=(page.extract_text() or "") + "\n"


     

    except FileNotFoundError:
        raise ValueError(f"{file_path} not found")

    except PdfReadError:
         raise ValueError("Invalid or corrupted PDF.")

    except PermissionError:
         raise ValueError("Permission denied.")
    

    except Exception as e:
          raise ValueError(f"Unexpected error: {e}")

    if not text.strip():
        raise ValueError("PDF contains no extractable text.")
  
   
      
    return text


def extract_pdf_bytes(contents:bytes)->str:
    text = ""
    try:
        reader = PdfReader(BytesIO(contents))
         
        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"
    except PdfReadError:
        raise ValueError("Invalid or corrupted pdf file")

    if not text.strip():
        raise ValueError("PDF contains no extractable text.")

    return text

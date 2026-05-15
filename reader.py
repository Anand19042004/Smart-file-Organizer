import os
from docx import Document
from pypdf import PdfReader
from pptx import Presentation
def read_file(path):
    ext = os.path.splitext(path)[1].lower()

    if ext == '.txt':
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
        
    elif ext == '.pdf':
        reader = PdfReader(path)
        text = ""
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"
        return text
    
    elif ext == '.pptx':
        pre = Presentation(path)
        s = []
        for slide in pre.slides:
            for shape in slide.shapes:
                if shape.has_text_frame:
                    for para in shape.text_frame.paragraphs:
                        s.append(para.text)
        return "n".join(s)

    elif ext == '.docx':
        doc = Document(path)
        d = []
        for p in doc.paragraphs:
            if p.text.strip():
                d.append(p.text)
        return "\n".join(d)
    
    else:
        return None

    
    
    
    

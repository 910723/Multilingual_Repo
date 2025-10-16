import os
import PyPDF2
from docx import Document

from typing import Tuple
import logging

logger = logging.getLogger(__name__)


class DocumentHandler:
    """Handle document upload, parsing, and conversion"""
    ALLOWED_EXTENSIONS = {'pdf', 'docx', 'txt', 'doc'}

    @staticmethod
    def allowed_file(filename: str) -> bool:
        """Check if file extension is allowed"""
        return '.' in filename and filename.rsplit('.', 1)[1].lower() in DocumentHandler.ALLOWED_EXTENSIONS
  
    @staticmethod
    def extract_text_from_pdf(filepath: str) -> str:
        """Extract text from PDF file"""
        try:
            text = ""
            with open(filepath, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                for page in reader.pages:
                    text += page.extract_text()
            return text
        except Exception as e:
            logger.error(f"Error extracting PDF: {str(e)}")
            raise

    @staticmethod
    def extract_text_from_docx(filepath: str) -> Tuple[str, dict]:
        """Extract text and metadata from DOCX file"""
        try:
            doc = Document(filepath)
            text = "\n".join([para.text for para in doc.paragraphs])
            # Preserve formatting metadata
            metadata = {
                'styles': {},
                'paragraphs': len(doc.paragraphs),
                'tables': len(doc.tables)
            }
            return text, metadata
        except Exception as e:
            logger.error(f"Error extracting DOCX: {str(e)}")
            raise

    @staticmethod
    def extract_text_from_txt(filepath: str) -> str:
        """Extract text from TXT file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            logger.error(f"Error reading TXT: {str(e)}")
            raise

    @staticmethod
    def extract_from_document(filepath: str) -> Tuple[str, dict]:
        """Extract text from any supported document format"""
        ext = filepath.rsplit('.', 1)[1].lower()
        if ext == 'pdf':
            text = DocumentHandler.extract_text_from_pdf(filepath)
            return text, {'format': 'pdf', 'pages': len(PyPDF2.PdfReader(filepath).pages)}
        elif ext == 'docx':
            return DocumentHandler.extract_text_from_docx(filepath)
        elif ext in ['txt', 'doc']:
            text = DocumentHandler.extract_text_from_txt(filepath)
            return text, {'format': ext}
        else:
            raise ValueError(f"Unsupported file format: {ext}")  
        
    @staticmethod
    def create_translated_docx(original_path: str, translated_text: str, output_path: str, metadata: dict = None):
        """Create a new DOCX document with translated text"""
        try:
            doc = Document(original_path) if os.path.exists(original_path) else Document()
            # Clear existing paragraphs
            for element in doc.element.body:
                element.getparent().remove(element)
            # Add translated text
            for paragraph in translated_text.split('\n'):
                if paragraph.strip():
                    doc.add_paragraph(paragraph)
            doc.save(output_path)
            logger.info(f"Translated DOCX saved: {output_path}")
        except Exception as e:
            logger.error(f"Error creating translated DOCX: {str(e)}")
            raise

    @staticmethod
    def create_translated_txt(translated_text: str, output_path: str):
        """Create a new TXT file with translated text"""
        try:
            with open(output_path, 'w', encoding='utf-8') as file:
                file.write(translated_text)
            logger.info(f"Translated TXT saved: {output_path}")
        except Exception as e:
            logger.error(f"Error creating translated TXT: {str(e)}")
            raise

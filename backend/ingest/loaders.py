import os
from typing import List, Dict
from pypdf import PdfReader
from backend.core.config import settings

class DocumentLoader:
    def __init__(self, directory: str):
        self.directory = directory

    def load_documents(self) -> List[Dict[str, str]]:
        """
        Walks through data/raw_docs and loads text from supported files.
        Returns a list of dicts: {'source': filename, 'content': text}
        """
        documents = []
        
        if not os.path.exists(self.directory):
            print(f"Directory {self.directory} does not exist.")
            return documents

        for root, _, files in os.walk(self.directory):
            for file in files:
                file_path = os.path.join(root, file)
                content = ""
                
                try:
                    if file.lower().endswith(".txt"):
                        with open(file_path, "r", encoding="utf-8") as f:
                            content = f.read()
                    
                    elif file.lower().endswith(".pdf"):
                        reader = PdfReader(file_path)
                        for page in reader.pages:
                            text = page.extract_text()
                            if text:
                                content += text + "\n"
                    
                    # Add more file types here (docx, md, etc.)

                    if content:
                        documents.append({
                            "source": file,
                            "content": self._clean_text(content)
                        })
                        print(f"Loaded: {file}")

                except Exception as e:
                    print(f"Error loading {file}: {e}")

        return documents

    def _clean_text(self, text: str) -> str:
        """Basic text cleaning."""
        # Replace multiple newlines with single space or single newline
        text = text.replace('\x00', '') # Remove null bytes
        return " ".join(text.split())
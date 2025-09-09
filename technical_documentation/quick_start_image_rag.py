#!/usr/bin/env python3
"""
Quick Start: Image-Enabled RAG in Library Mode
This works with your current setup - just add the dependencies!
"""

import os
from pathlib import Path
from typing import List, Dict, Any
from Pdf_agent.rag_tools import PDFRAGTool

# Additional imports for image processing
try:
    from PIL import Image
    import pytesseract
    from pdf2image import convert_from_path
    import fitz  # PyMuPDF
    print("✅ Image processing libraries available")
except ImportError as e:
    print(f"⚠️  Missing dependency: {e}")
    print("Run: pip install pytesseract pdf2image Pillow PyMuPDF")


class ImageEnabledPDFRAGTool(PDFRAGTool):
    """Extends your existing RAG tool with image capabilities"""
    
    def __init__(self):
        super().__init__()
        self.supported_images = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']
        print("🖼️ Image processing enabled for RAG system")
    
    def process_image_file(self, image_path: str) -> Dict[str, Any]:
        """
        Process a standalone image file
        """
        try:
            # Open image
            image = Image.open(image_path)
            
            # Extract text using OCR
            text_content = pytesseract.image_to_string(image)
            
            # Create document content
            content = f"""
            Image File: {Path(image_path).name}
            Image Size: {image.size}
            Format: {image.format}
            
            Text extracted from image:
            {text_content}
            """
            
            # Add to vector store (using existing method)
            self.vectorstore.add_texts(
                texts=[content],
                metadatas=[{
                    "source": image_path,
                    "type": "image",
                    "has_text": len(text_content.strip()) > 0
                }]
            )
            
            return {
                "status": "success",
                "file": image_path,
                "text_extracted": len(text_content),
                "message": f"Image processed and indexed successfully"
            }
            
        except Exception as e:
            return {
                "status": "error",
                "file": image_path,
                "message": str(e)
            }
    
    def process_pdf_with_images(self, pdf_path: str) -> Dict[str, Any]:
        """
        Enhanced PDF processing that handles embedded images
        """
        try:
            # First, process text normally
            result = self.add_single_document(pdf_path)
            
            # Now extract and process images
            pdf_document = fitz.open(pdf_path)
            images_processed = 0
            
            for page_num in range(pdf_document.page_count):
                page = pdf_document[page_num]
                image_list = page.get_images(full=True)
                
                for img_index, img in enumerate(image_list):
                    # Extract image
                    xref = img[0]
                    base_image = pdf_document.extract_image(xref)
                    image_bytes = base_image["image"]
                    
                    # Convert to PIL Image
                    image = Image.open(io.BytesIO(image_bytes))
                    
                    # OCR the image
                    image_text = pytesseract.image_to_string(image)
                    
                    if image_text.strip():
                        # Add image text to vector store
                        content = f"""
                        [Image from {Path(pdf_path).name}, Page {page_num + 1}]
                        {image_text}
                        """
                        
                        self.vectorstore.add_texts(
                            texts=[content],
                            metadatas=[{
                                "source": pdf_path,
                                "type": "pdf_image",
                                "page": page_num + 1,
                                "image_index": img_index
                            }]
                        )
                        images_processed += 1
            
            pdf_document.close()
            
            return {
                "status": "success",
                "file": pdf_path,
                "text_chunks": result.get("chunks_created", 0),
                "images_processed": images_processed,
                "message": f"PDF with {images_processed} images processed"
            }
            
        except Exception as e:
            return {
                "status": "error",
                "file": pdf_path,
                "message": str(e)
            }
    
    def process_scanned_pdf(self, pdf_path: str) -> Dict[str, Any]:
        """
        Handle scanned PDFs (PDFs that are just images)
        """
        try:
            # Convert PDF pages to images
            images = convert_from_path(pdf_path)
            
            all_text = []
            for i, image in enumerate(images):
                # OCR each page
                page_text = pytesseract.image_to_string(image)
                all_text.append(f"Page {i+1}:\n{page_text}")
            
            # Combine all pages
            full_text = "\n\n".join(all_text)
            
            # Split and add to vector store
            chunks = self.text_splitter.split_text(full_text)
            self.vectorstore.add_texts(
                texts=chunks,
                metadatas=[{
                    "source": pdf_path,
                    "type": "scanned_pdf",
                    "chunk": i,
                    "total_pages": len(images)
                } for i in range(len(chunks))]
            )
            
            return {
                "status": "success",
                "file": pdf_path,
                "pages_processed": len(images),
                "chunks_created": len(chunks),
                "message": "Scanned PDF processed with OCR"
            }
            
        except Exception as e:
            return {
                "status": "error",
                "file": pdf_path,
                "message": str(e)
            }
    
    def smart_process_document(self, file_path: str) -> Dict[str, Any]:
        """
        Automatically detect and process any document type
        """
        file_ext = Path(file_path).suffix.lower()
        
        if file_ext in self.supported_images:
            print(f"🖼️ Processing image: {file_path}")
            return self.process_image_file(file_path)
        
        elif file_ext == '.pdf':
            # Check if it's a scanned PDF
            from langchain_community.document_loaders import PyPDFLoader
            loader = PyPDFLoader(file_path)
            pages = loader.load()
            text_content = " ".join([p.page_content for p in pages])
            
            if len(text_content.strip()) < 100:
                # Likely a scanned PDF
                print(f"📄 Processing scanned PDF: {file_path}")
                return self.process_scanned_pdf(file_path)
            else:
                # Regular PDF, but check for images too
                print(f"📑 Processing PDF with image extraction: {file_path}")
                return self.process_pdf_with_images(file_path)
        
        else:
            # Use existing method for other files
            print(f"📝 Processing text document: {file_path}")
            return self.add_single_document(file_path)
    
    def batch_process_folder(self, folder_path: str = "./Documents"):
        """
        Process all documents in a folder, including images
        """
        results = []
        
        for file_name in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file_name)
            if os.path.isfile(file_path):
                result = self.smart_process_document(file_path)
                results.append(result)
                print(f"  - {file_name}: {result['status']}")
        
        # Summary
        successful = [r for r in results if r['status'] == 'success']
        print(f"\n✅ Successfully processed: {len(successful)}/{len(results)} files")
        
        total_images = sum(r.get('images_processed', 0) for r in successful)
        if total_images > 0:
            print(f"🖼️ Total images processed: {total_images}")
        
        return results


# Example usage
if __name__ == "__main__":
    print("="*60)
    print("Image-Enabled RAG System - Quick Start")
    print("="*60)
    
    # Initialize the enhanced RAG tool
    rag = ImageEnabledPDFRAGTool()
    
    # Example 1: Process a single image
    print("\n1. Processing a single image:")
    # result = rag.process_image_file("./Documents/screenshot.png")
    # print(result)
    
    # Example 2: Process a PDF with images
    print("\n2. Processing a PDF with embedded images:")
    # result = rag.process_pdf_with_images("./Documents/report_with_charts.pdf")
    # print(result)
    
    # Example 3: Process entire folder
    print("\n3. Processing all documents in folder:")
    # results = rag.batch_process_folder("./Documents")
    
    # Example 4: Search including image content
    print("\n4. Searching across text and image content:")
    query = "Show me information from diagrams and charts"
    results = rag.search_documents(query)
    print(f"Found {len(results)} relevant results")
    
    print("\n" + "="*60)
    print("✅ Image processing ready in library mode!")
    print("No server needed - everything runs locally!")
    print("="*60) 
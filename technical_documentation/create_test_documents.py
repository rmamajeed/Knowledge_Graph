#!/usr/bin/env python3
"""
Create test documents for Phase 2.1 features:
1. PDF with tables
2. Image with text for OCR testing
"""

import os
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import numpy as np

def create_pdf_with_tables():
    """Create a PDF document with multiple tables"""
    pdf_path = "Documents/test_table_document.pdf"
    
    # Create the PDF
    doc = SimpleDocTemplate(pdf_path, pagesize=letter)
    elements = []
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Add title
    title = Paragraph("Q1 2025 Financial Report - Test Document", styles['Title'])
    elements.append(title)
    elements.append(Spacer(1, 0.5*inch))
    
    # Add description
    description = Paragraph("This document contains tables for testing table extraction capabilities.", styles['Normal'])
    elements.append(description)
    elements.append(Spacer(1, 0.3*inch))
    
    # Create first table - Revenue by Region
    elements.append(Paragraph("Revenue by Region (in millions)", styles['Heading2']))
    elements.append(Spacer(1, 0.2*inch))
    
    data1 = [
        ['Region', 'Q1 2024', 'Q1 2025', 'YoY Growth'],
        ['North America', '$450.5', '$520.3', '15.5%'],
        ['Europe', '$320.2', '$385.7', '20.5%'],
        ['Asia Pacific', '$280.8', '$310.5', '10.6%'],
        ['Latin America', '$95.3', '$108.9', '14.3%'],
        ['Total', '$1,146.8', '$1,325.4', '15.6%']
    ]
    
    table1 = Table(data1)
    table1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(table1)
    elements.append(Spacer(1, 0.5*inch))
    
    # Create second table - Product Performance
    elements.append(Paragraph("Product Performance Metrics", styles['Heading2']))
    elements.append(Spacer(1, 0.2*inch))
    
    data2 = [
        ['Product Line', 'Units Sold', 'Revenue', 'Margin %'],
        ['Electric Vehicles', '45,230', '$2.1B', '22.5%'],
        ['Hybrid Vehicles', '78,450', '$2.8B', '18.3%'],
        ['Traditional', '125,600', '$3.5B', '15.2%'],
        ['Commercial', '22,300', '$1.8B', '25.7%']
    ]
    
    table2 = Table(data2)
    table2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lightblue),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    elements.append(table2)
    elements.append(Spacer(1, 0.3*inch))
    
    # Add some text content
    conclusion = Paragraph("The financial results show strong growth across all regions with particularly strong performance in Europe and Electric Vehicle segments.", styles['Normal'])
    elements.append(conclusion)
    
    # Build the PDF
    doc.build(elements)
    print(f"✅ Created PDF with tables: {pdf_path}")
    return pdf_path

def create_ocr_test_image():
    """Create an image with text for OCR testing"""
    image_path = "Documents/ocr_test_image.png"
    
    # Create a white image
    width, height = 800, 600
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    # Try to use a better font, fall back to default if not available
    try:
        # Try to use a TrueType font
        font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
        font_normal = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    except:
        # Fall back to default font
        font_large = ImageFont.load_default()
        font_normal = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # Add text content
    y_position = 50
    
    # Title
    draw.text((50, y_position), "OCR Test Document", font=font_large, fill='black')
    y_position += 80
    
    # Company info
    draw.text((50, y_position), "TechCorp Annual Meeting Minutes", font=font_normal, fill='darkblue')
    y_position += 50
    
    draw.text((50, y_position), "Date: January 15, 2025", font=font_small, fill='black')
    y_position += 30
    
    draw.text((50, y_position), "Location: San Francisco, CA", font=font_small, fill='black')
    y_position += 60
    
    # Key points
    draw.text((50, y_position), "Key Decisions:", font=font_normal, fill='darkgreen')
    y_position += 40
    
    points = [
        "1. Approved $50M budget for R&D expansion",
        "2. New product launch scheduled for Q3 2025",
        "3. Partnership with GlobalTech confirmed",
        "4. Employee count to increase by 25%"
    ]
    
    for point in points:
        draw.text((80, y_position), point, font=font_small, fill='black')
        y_position += 35
    
    y_position += 30
    
    # Financial summary
    draw.text((50, y_position), "Financial Highlights:", font=font_normal, fill='darkgreen')
    y_position += 40
    
    draw.text((80, y_position), "Revenue: $875.5 million (↑ 18.5% YoY)", font=font_small, fill='black')
    y_position += 35
    
    draw.text((80, y_position), "EBITDA: $156.3 million", font=font_small, fill='black')
    y_position += 35
    
    draw.text((80, y_position), "Net Profit Margin: 12.8%", font=font_small, fill='black')
    y_position += 60
    
    # Footer
    draw.text((50, y_position), "Contact: info@techcorp.com | Phone: 555-0123", font=font_small, fill='gray')
    
    # Add a border
    draw.rectangle([20, 20, width-20, height-20], outline='black', width=2)
    
    # Save the image
    img.save(image_path)
    print(f"✅ Created OCR test image: {image_path}")
    return image_path

def create_mixed_image_with_table():
    """Create an image that contains both text and a table-like structure"""
    image_path = "Documents/image_with_table.jpg"
    
    # Create a white image
    width, height = 900, 700
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    try:
        font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        font_normal = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    except:
        font_title = ImageFont.load_default()
        font_normal = ImageFont.load_default()
    
    # Title
    draw.text((50, 30), "Sales Report - Screenshot", font=font_title, fill='black')
    
    # Draw a table structure
    table_x = 50
    table_y = 100
    cell_width = 150
    cell_height = 40
    
    # Table headers
    headers = ["Month", "Sales ($)", "Units", "Growth %"]
    for i, header in enumerate(headers):
        x = table_x + i * cell_width
        draw.rectangle([x, table_y, x + cell_width, table_y + cell_height], outline='black', width=2)
        draw.text((x + 10, table_y + 10), header, font=font_normal, fill='black')
    
    # Table data
    data = [
        ["January", "125,000", "450", "+12%"],
        ["February", "132,500", "478", "+6%"],
        ["March", "145,800", "525", "+10%"],
        ["April", "138,200", "498", "-5%"]
    ]
    
    for row_idx, row_data in enumerate(data):
        y = table_y + (row_idx + 1) * cell_height
        for col_idx, cell_data in enumerate(row_data):
            x = table_x + col_idx * cell_width
            draw.rectangle([x, y, x + cell_width, y + cell_height], outline='black', width=1)
            draw.text((x + 10, y + 10), cell_data, font=font_normal, fill='black')
    
    # Add notes below the table
    notes_y = table_y + (len(data) + 1) * cell_height + 50
    draw.text((50, notes_y), "Notes: Q1 performance exceeded expectations", font=font_normal, fill='darkblue')
    draw.text((50, notes_y + 30), "Target for Q2: $450,000 total revenue", font=font_normal, fill='darkgreen')
    
    # Save as JPEG
    img.save(image_path, 'JPEG')
    print(f"✅ Created image with table: {image_path}")
    return image_path

def main():
    """Create all test documents"""
    print("\n" + "="*60)
    print("Creating Test Documents for Phase 2.1 Features")
    print("="*60)
    
    # Ensure Documents folder exists
    os.makedirs("Documents", exist_ok=True)
    
    try:
        # Create PDF with tables
        pdf_path = create_pdf_with_tables()
        
        # Create OCR test image
        ocr_image_path = create_ocr_test_image()
        
        # Create mixed image with table
        mixed_image_path = create_mixed_image_with_table()
        
        print("\n" + "="*60)
        print("✅ All test documents created successfully!")
        print("="*60)
        print("\nTest files created:")
        print(f"1. {pdf_path} - PDF with financial tables")
        print(f"2. {ocr_image_path} - PNG image with text for OCR")
        print(f"3. {mixed_image_path} - JPEG image with table structure")
        print("\nThese files are ready for testing the Phase 2.1 features:")
        print("- Table extraction from PDFs")
        print("- OCR text extraction from images")
        print("- Hybrid search capabilities")
        
    except Exception as e:
        print(f"❌ Error creating test documents: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main() 
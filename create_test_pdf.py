from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO
import os

# Create a simple PDF with test content
buffer = BytesIO()
c = canvas.Canvas(buffer, pagesize=letter)
c.drawString(100, 750, "Test PDF Document")
c.drawString(100, 700, "This is a test document for PDF AI Tutor")
c.drawString(100, 650, "Machine Learning is a subset of AI")
c.drawString(100, 600, "It helps computers learn from data without explicit programming")
c.drawString(100, 550, "Key concepts include supervised learning, unsupervised learning, and reinforcement learning")
c.showPage()
c.save()
buffer.seek(0)

# Save the PDF
with open("test_document.pdf", "wb") as f:
    f.write(buffer.getvalue())

print("✅ Test PDF created: test_document.pdf")

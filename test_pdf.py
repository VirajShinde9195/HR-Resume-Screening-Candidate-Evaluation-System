from tools.pdf_reader import PDFReader

text = PDFReader.extract_text("resumes/sample_resume.pdf")

print(text)
from studybuddy.pdf_reader import extract_text
from studybuddy.chains import summarize_text

pdf_path = "data/pdfs/sample.pdf"

print("\n========== PDF TEXT EXTRACTION ==========\n")

text = extract_text(pdf_path)

if not text.strip():
    raise ValueError("No text found in PDF. Please check your PDF.")

print("PDF text extracted successfully!")

print("\n========== DOCUMENT SUMMARY ==========\n")

summary = summarize_text(text)

print(summary)
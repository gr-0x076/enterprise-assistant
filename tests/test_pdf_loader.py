from ingestion.pdf_loader import load_pdf

# Load one sample PDF from your data folder
docs = load_pdf(r"C:\Users\grmoh\Downloads\Projects\enterprise_assistant\data\pdfs\IITM BS Degree Programme - Student Handbook (Updated 24042026) - Student version.pdf")


# Print first two Document objects to verify
for d in docs[:2]:
    print(d)

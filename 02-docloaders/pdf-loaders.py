from langchain_community.document_loaders import PDFPlumberLoader

loader = PDFPlumberLoader('02-docloaders/pdf.pdf')
docs = loader.load()

print("Total Pages:", len(docs))
print(docs[0].page_content)

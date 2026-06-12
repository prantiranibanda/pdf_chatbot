from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

pdf_path = Path(__file__).parent/"test.pdf"

loader = PyPDFLoader(file_path = pdf_path)
docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
	chunk_size=100,
	chunk_overlap=20
)

chunks = text_splitter.split_documents(documents=docs)


# print(chunks[2])
# print(docs)



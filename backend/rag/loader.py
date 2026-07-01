from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
def extract_pdf(path):

    reader = PdfReader(path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text
    splitter = RecursiveCharacterTextSplitter(

        chunk_size=800,

        chunk_overlap=100
    )
    chunks = splitter.split_text(text)
    return chunks
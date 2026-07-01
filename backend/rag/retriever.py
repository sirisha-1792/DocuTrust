import chromadb
from sentence_transformers import SentenceTransformer


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


client = chromadb.PersistentClient(
    path="./chroma_db"
)


collection = client.get_collection(
    name="documents"
)

def search_documents(question):


    embedding = model.encode(question)


    results = collection.query(

        query_embeddings=[
            embedding.tolist()
        ],

        n_results=5

    )


    print("RETRIEVED:")
    print(results["documents"])


    return "\n\n".join(results["documents"][0])